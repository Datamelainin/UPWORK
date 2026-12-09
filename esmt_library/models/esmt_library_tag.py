from odoo import fields, models


class EsmtLibraryTag(models.Model):
    """Mot-clé libre servant à l'indexation et à la recherche."""
    _name = 'esmt.library.tag'
    _description = "Mot-clé"
    _order = 'name, id'

    name = fields.Char(string="Mot-clé", required=True)
    color = fields.Integer(string="Couleur")

    _name_uniq = models.Constraint("UNIQUE (name)", "Ce mot-clé existe déjà.")
