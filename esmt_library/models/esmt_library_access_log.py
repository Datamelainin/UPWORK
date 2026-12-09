from odoo import fields, models


class EsmtLibraryAccessLog(models.Model):
    """Journal des consultations et téléchargements.

    Chaque ligne est écrite par le contrôleur, en sudo, au moment où le
    fichier est servi. Le journal est en lecture seule pour le personnel :
    une trace d'audit ne se modifie pas.
    """
    _name = 'esmt.library.access.log'
    _description = "Journal des accès"
    _order = 'access_date desc, id desc'

    access_date = fields.Datetime(string="Date", required=True, default=fields.Datetime.now, readonly=True, index=True)
    access_type = fields.Selection(
        [('view', "Consultation"), ('download', "Téléchargement")], string="Type d'accès", required=True, readonly=True,
    )
    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, readonly=True, index=True, ondelete='cascade',
    )
    file_id = fields.Many2one('esmt.library.file', string="Fichier", readonly=True, ondelete='set null')
    member_id = fields.Many2one('esmt.library.member', string="Usager", readonly=True, ondelete='set null')
    member_category_id = fields.Many2one(related='member_id.category_id', store=True, string="Catégorie d'usager")
    category_id = fields.Many2one(related='resource_id.category_id', store=True, string="Catégorie documentaire")
    resource_type = fields.Selection(related='resource_id.resource_type', store=True)
    user_id = fields.Many2one('res.users', string="Utilisateur", readonly=True, ondelete='set null')
    ip_address = fields.Char(string="Adresse IP", readonly=True)
