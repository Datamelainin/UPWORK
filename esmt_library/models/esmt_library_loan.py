from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

LOAN_STATES = [
    ('draft', "Brouillon"),
    ('ongoing', "En cours"),
    ('returned', "Restitué"),
    ('expired', "Expiré"),
    ('cancelled', "Annulé"),
]


class EsmtLibraryLoan(models.Model):
    """Emprunt numérique d'une ressource à accès restreint.

    Un emprunt numérique ne déplace aucun objet : il ouvre un droit de
    consultation pendant une durée limitée et consomme une licence. À
    l'échéance, la tâche planifiée le passe à « Expiré », ce qui révoque
    l'accès et libère la licence pour la réservation suivante.
    """
    _name = 'esmt.library.loan'
    _description = "Emprunt"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_start desc, id desc'

    name = fields.Char(
        string="Référence", required=True, copy=False, readonly=True,
        default=lambda self: self.env._("Nouveau"),
    )
    member_id = fields.Many2one(
        'esmt.library.member', string="Usager", required=True, index=True, ondelete='restrict', tracking=True,
    )
    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, index=True, ondelete='restrict', tracking=True,
        domain=[('access_level', '=', 'restricted'), ('state', '=', 'published')],
    )
    date_start = fields.Date(string="Date de début", required=True, default=fields.Date.context_today, tracking=True)
    date_due = fields.Date(
        string="Échéance", compute='_compute_date_due', store=True, readonly=False, precompute=True,
        required=True, tracking=True,
    )
    date_return = fields.Date(string="Date de restitution", readonly=True, copy=False)
    state = fields.Selection(LOAN_STATES, string="État", default='draft', required=True, tracking=True, copy=False)
    is_overdue = fields.Boolean(string="Échéance dépassée", compute='_compute_is_overdue')
    extension_count = fields.Integer(string="Prolongations", readonly=True, copy=False)

    _dates_check = models.Constraint("CHECK (date_due >= date_start)", "L'échéance doit suivre la date de début.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', self.env._("Nouveau")) == self.env._("Nouveau"):
                vals['name'] = self.env['ir.sequence'].next_by_code('esmt.library.loan')
        return super().create(vals_list)

    @api.depends('date_start', 'member_id.category_id.loan_duration')
    def _compute_date_due(self):
        for loan in self:
            duration = loan.member_id.category_id.loan_duration or 14
            loan.date_due = (loan.date_start or fields.Date.context_today(loan)) + timedelta(days=duration)

    @api.depends('date_due', 'state')
    def _compute_is_overdue(self):
        today = fields.Date.context_today(self)
        for loan in self:
            loan.is_overdue = loan.state == 'ongoing' and loan.date_due < today

    # ----------------------------------------------------------- Contraintes
    @api.constrains('state', 'member_id', 'resource_id')
    def _check_loan_rules(self):
        """Règles de gestion RG-E1 à RG-E5, vérifiées à l'activation."""
        for loan in self.filtered(lambda l: l.state == 'ongoing'):
            resource, member = loan.resource_id, loan.member_id
            if resource.access_level != 'restricted':
                raise ValidationError(self.env._(
                    "Seules les ressources à accès restreint s'empruntent ; « %s » est directement accessible.",
                    resource.name,
                ))
            if resource.state != 'published':
                raise ValidationError(self.env._("La ressource « %s » n'est pas publiée.", resource.name))
            if not member.is_card_valid:
                raise ValidationError(self.env._("La carte de l'usager %s n'est plus valide.", member.name))
            if resource.allowed_member_category_ids and member.category_id not in resource.allowed_member_category_ids:
                raise ValidationError(self.env._(
                    "La catégorie « %(cat)s » n'est pas autorisée pour cette ressource.", cat=member.category_id.name,
                ))
            ongoing = self.search([('state', '=', 'ongoing')])
            same = ongoing.filtered(lambda l: l.member_id == member and l.resource_id == resource)
            if len(same) > 1:
                raise ValidationError(self.env._("%s a déjà un emprunt en cours pour cette ressource.", member.name))
            if len(ongoing.filtered(lambda l: l.member_id == member)) > member.category_id.max_loans:
                raise ValidationError(self.env._(
                    "Quota atteint : %(cat)s limite les emprunts simultanés à %(max)s.",
                    cat=member.category_id.name, max=member.category_id.max_loans,
                ))
            # Une réservation « Disponible » bloque une licence pour son
            # titulaire : elle compte comme un emprunt pour les autres.
            held = self.env['esmt.library.reservation'].sudo().search_count([
                ('resource_id', '=', resource.id), ('state', '=', 'available'), ('member_id', '!=', member.id),
            ])
            if len(ongoing.filtered(lambda l: l.resource_id == resource)) + held > resource.license_count:
                raise ValidationError(self.env._(
                    "Aucune licence disponible pour « %s ». Vous pouvez la réserver.", resource.name,
                ))

    # --------------------------------------------------------------- Actions
    def action_confirm(self):
        if self.filtered(lambda l: l.state != 'draft'):
            raise UserError(self.env._("Seul un emprunt en brouillon peut être activé."))
        self.state = 'ongoing'

    def action_return(self):
        if self.filtered(lambda l: l.state != 'ongoing'):
            raise UserError(self.env._("Seul un emprunt en cours peut être restitué."))
        self.write({'state': 'returned', 'date_return': fields.Date.context_today(self)})
        self.resource_id._library_process_reservation_queue()

    def action_cancel(self):
        if self.filtered(lambda l: l.state not in ('draft', 'ongoing')):
            raise UserError(self.env._("Cet emprunt est déjà clos."))
        resources = self.filtered(lambda l: l.state == 'ongoing').resource_id
        self.state = 'cancelled'
        resources._library_process_reservation_queue()

    @api.model
    def _cron_expire_loans(self):
        """Tâche planifiée quotidienne : expiration des emprunts échus."""
        today = fields.Date.context_today(self)
        loans = self.search([('state', '=', 'ongoing'), ('date_due', '<', today)])
        loans.state = 'expired'
        for loan in loans:
            loan.message_post(body=self.env._("Emprunt expiré automatiquement : l'accès a été révoqué."))
        loans.resource_id._library_process_reservation_queue()
        return loans
