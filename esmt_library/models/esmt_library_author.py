from odoo import api, fields, models


class EsmtLibraryAuthor(models.Model):
    """Auteur ou contributeur (auteur, directeur de mémoire, traducteur...).

    Le rôle n'est pas porté par l'auteur mais par l'association
    CONTRIBUER (modèle esmt.library.contribution) : une même personne peut
    être auteur d'un ouvrage et directrice d'un mémoire.
    """
    _name = 'esmt.library.author'
    _description = "Auteur / contributeur"
    _order = 'last_name, first_name, id'

    first_name = fields.Char(string="Prénom")
    last_name = fields.Char(string="Nom", required=True)
    name = fields.Char(string="Nom complet", compute='_compute_name', store=True, index='trigram')
    email = fields.Char(string="Courriel")
    institution = fields.Char(string="Institution de rattachement")
    orcid = fields.Char(string="ORCID", help="Identifiant chercheur, ex. 0000-0002-1825-0097")
    biography = fields.Html(string="Biographie")
    contribution_ids = fields.One2many('esmt.library.contribution', 'author_id', string="Contributions")
    resource_count = fields.Integer(string="Ressources", compute='_compute_resource_count')
    active = fields.Boolean(default=True)

    _orcid_uniq = models.UniqueIndex("(orcid) WHERE orcid IS NOT NULL", "Cet ORCID est déjà attribué.")

    @api.depends('first_name', 'last_name')
    def _compute_name(self):
        for author in self:
            author.name = " ".join(filter(None, [author.first_name, (author.last_name or '').upper()]))

    @api.depends('contribution_ids.resource_id')
    def _compute_resource_count(self):
        for author in self:
            author.resource_count = len(author.contribution_ids.resource_id)

    def action_view_resources(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.env._("Ressources de %s", self.name),
            'res_model': 'esmt.library.resource',
            'view_mode': 'kanban,list,form',
            'domain': [('contribution_ids.author_id', '=', self.id)],
        }
