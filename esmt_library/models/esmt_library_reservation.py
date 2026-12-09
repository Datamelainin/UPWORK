from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

RESERVATION_STATES = [
    ('waiting', "En attente"),
    ('available', "Disponible"),
    ('done', "Transformée en emprunt"),
    ('expired', "Expirée"),
    ('cancelled', "Annulée"),
]


class EsmtLibraryReservation(models.Model):
    """Réservation d'une ressource à accès restreint dont toutes les
    licences sont en cours d'emprunt.

    Cycle de vie : En attente -> Disponible (une licence se libère, elle
    est bloquée pour l'usager pendant un délai) -> Transformée en emprunt,
    ou Expirée si l'usager ne la retire pas à temps.
    """
    _name = 'esmt.library.reservation'
    _description = "Réservation"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_request desc, id desc'

    member_id = fields.Many2one(
        'esmt.library.member', string="Usager", required=True, index=True, ondelete='cascade', tracking=True,
    )
    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, index=True, ondelete='cascade', tracking=True,
        domain=[('access_level', '=', 'restricted'), ('state', '=', 'published')],
    )
    date_request = fields.Datetime(string="Date de demande", required=True, default=fields.Datetime.now, readonly=True)
    date_available = fields.Date(string="Disponible depuis", readonly=True, copy=False)
    date_expiry = fields.Date(string="À retirer avant le", readonly=True, copy=False)
    state = fields.Selection(RESERVATION_STATES, string="État", default='waiting', required=True, tracking=True, copy=False)
    loan_id = fields.Many2one('esmt.library.loan', string="Emprunt généré", readonly=True, copy=False)
    queue_position = fields.Integer(string="Rang dans la file", compute='_compute_queue_position')

    @api.depends('state', 'date_request', 'resource_id')
    def _compute_queue_position(self):
        for reservation in self:
            if reservation.state != 'waiting' or not reservation.id:
                reservation.queue_position = 0
                continue
            reservation.queue_position = self.sudo().search_count([
                ('resource_id', '=', reservation.resource_id.id),
                ('state', '=', 'waiting'),
                '|', ('date_request', '<', reservation.date_request),
                '&', ('date_request', '=', reservation.date_request), ('id', '<=', reservation.id),
            ])

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su and not self.env.user.has_group('esmt_library.group_library_librarian'):
            # Un lecteur ne choisit ni l'état ni la date de sa demande :
            # il pourrait sinon passer devant les autres dans la file.
            vals_list = [
                {name: value for name, value in vals.items() if name in ('member_id', 'resource_id')}
                for vals in vals_list
            ]
        reservations = super().create(vals_list)
        reservations._check_creation_rules()
        return reservations

    def _check_creation_rules(self):
        """Règles RG-R1 à RG-R4, vérifiées à la création seulement."""
        Reservation = self.sudo()
        for reservation in self:
            resource, member = reservation.resource_id, reservation.member_id
            if resource.access_level != 'restricted':
                raise ValidationError(self.env._("Seules les ressources à accès restreint se réservent."))
            if resource.sudo().available_license_count > 0 and not resource.sudo().reservation_ids.filtered(
                lambda r: r.state in ('waiting', 'available') and r != reservation
            ):
                raise ValidationError(self.env._(
                    "Une licence de « %s » est disponible : empruntez directement la ressource.", resource.name,
                ))
            if Reservation.search_count([
                ('member_id', '=', member.id), ('resource_id', '=', resource.id),
                ('state', 'in', ('waiting', 'available')), ('id', '!=', reservation.id),
            ]):
                raise ValidationError(self.env._("%s a déjà une réservation active pour cette ressource.", member.name))
            if self.env['esmt.library.loan'].sudo().search_count([
                ('member_id', '=', member.id), ('resource_id', '=', resource.id), ('state', '=', 'ongoing'),
            ]):
                raise ValidationError(self.env._("%s a déjà cette ressource en emprunt.", member.name))
            active = Reservation.search_count([
                ('member_id', '=', member.id), ('state', 'in', ('waiting', 'available')),
            ])
            if active > member.category_id.max_reservations:
                raise ValidationError(self.env._(
                    "Quota atteint : %(cat)s limite les réservations simultanées à %(max)s.",
                    cat=member.category_id.name, max=member.category_id.max_reservations,
                ))

    def _library_make_available(self):
        hold_days = self.env['ir.config_parameter'].sudo().get_int('esmt_library.reservation_hold_days', 3)
        today = fields.Date.context_today(self)
        self.write({
            'state': 'available',
            'date_available': today,
            'date_expiry': today + timedelta(days=hold_days),
        })
        for reservation in self:
            reservation.message_post(body=self.env._(
                "La ressource « %(res)s » est disponible pour vous jusqu'au %(date)s.",
                res=reservation.resource_id.name, date=reservation.date_expiry,
            ))

    def action_convert_to_loan(self):
        self.ensure_one()
        self.check_access('read')  # le lecteur ne peut agir que sur ses réservations
        if self.state != 'available':
            raise UserError(self.env._("Seule une réservation disponible peut être transformée en emprunt."))
        # L'emprunt est créé en sudo : un lecteur ne crée pas d'emprunt
        # directement, mais sa réservation disponible lui en ouvre le droit.
        loan = self.env['esmt.library.loan'].sudo().create({
            'member_id': self.member_id.id,
            'resource_id': self.resource_id.id,
        })
        self.sudo().write({'state': 'done', 'loan_id': loan.id})
        loan.action_confirm()
        return loan._get_records_action()

    def action_cancel(self):
        # Le lecteur n'a pas le droit d'écriture sur les réservations : on
        # vérifie qu'il peut lire celles-ci (donc qu'elles sont à lui), puis
        # on écrit en sudo un état fixe et contrôlé.
        self.check_access('read')
        if self.filtered(lambda r: r.state not in ('waiting', 'available')):
            raise UserError(self.env._("Cette réservation est déjà close."))
        released = self.filtered(lambda r: r.state == 'available').resource_id
        self.sudo().state = 'cancelled'
        released._library_process_reservation_queue()

    @api.model
    def _cron_expire_reservations(self):
        today = fields.Date.context_today(self)
        reservations = self.search([('state', '=', 'available'), ('date_expiry', '<', today)])
        reservations.state = 'expired'
        reservations.resource_id._library_process_reservation_queue()
        return reservations
