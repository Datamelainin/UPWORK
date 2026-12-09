from odoo import api, fields, models
from odoo.exceptions import AccessError


class EsmtLibraryMember(models.Model):
    """Usager de la bibliothèque (étudiant, enseignant, chercheur...).

    L'usager est relié, quand il en possède un, à son compte utilisateur
    Odoo (res.users) : c'est ce lien qui permet aux règles d'accès de
    restreindre un lecteur à ses propres emprunts et réservations.
    """
    _name = 'esmt.library.member'
    _description = "Usager"
    _inherit = ['mail.thread']
    _order = 'name, id'

    name = fields.Char(string="Nom complet", required=True, tracking=True)
    card_number = fields.Char(
        string="N° de carte", required=True, copy=False, readonly=True,
        default=lambda self: self.env._("Nouveau"),
    )
    registration_number = fields.Char(string="Matricule", tracking=True)
    category_id = fields.Many2one(
        'esmt.library.member.category', string="Catégorie d'usager",
        required=True, ondelete='restrict', tracking=True,
    )
    user_id = fields.Many2one('res.users', string="Utilisateur Odoo", ondelete='set null', tracking=True)
    email = fields.Char(string="Courriel")
    phone = fields.Char(string="Téléphone")
    program = fields.Char(string="Filière / département")
    date_expiry = fields.Date(string="Fin de validité de la carte", tracking=True)
    is_card_valid = fields.Boolean(string="Carte valide", compute='_compute_is_card_valid')
    loan_ids = fields.One2many('esmt.library.loan', 'member_id', string="Emprunts")
    reservation_ids = fields.One2many('esmt.library.reservation', 'member_id', string="Réservations")
    active_loan_count = fields.Integer(string="Emprunts en cours", compute='_compute_counts')
    active_reservation_count = fields.Integer(string="Réservations actives", compute='_compute_counts')
    active = fields.Boolean(default=True)

    _card_number_uniq = models.Constraint("UNIQUE (card_number)", "Ce numéro de carte existe déjà.")
    _user_uniq = models.UniqueIndex("(user_id) WHERE user_id IS NOT NULL", "Cet utilisateur est déjà lié à un usager.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('card_number', self.env._("Nouveau")) == self.env._("Nouveau"):
                vals['card_number'] = self.env['ir.sequence'].next_by_code('esmt.library.member')
        return super().create(vals_list)

    @api.depends('date_expiry')
    def _compute_is_card_valid(self):
        today = fields.Date.context_today(self)
        for member in self:
            member.is_card_valid = member.active and (not member.date_expiry or member.date_expiry >= today)

    @api.depends('loan_ids.state', 'reservation_ids.state')
    def _compute_counts(self):
        for member in self:
            member.active_loan_count = len(member.loan_ids.filtered(lambda l: l.state == 'ongoing'))
            member.active_reservation_count = len(
                member.reservation_ids.filtered(lambda r: r.state in ('waiting', 'available'))
            )

    @api.model
    def _get_current_member(self):
        """Usager lié à l'utilisateur connecté (AccessError s'il n'en a pas).

        sudo() est justifié : l'appelant doit pouvoir identifier l'usager
        avant tout contrôle d'accès ; on ne renvoie qu'un seul enregistrement
        filtré sur l'utilisateur courant.
        """
        member = self.sudo().search([('user_id', '=', self.env.uid)], limit=1).sudo(False)
        if not member:
            raise AccessError(self.env._("Votre compte n'est lié à aucune carte d'usager."))
        return member
