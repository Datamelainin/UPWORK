from odoo import fields, models


class EsmtLibraryDiscipline(models.Model):
    """Discipline scientifique (Informatique, Télécommunications, Management...).

    Une ressource peut relever de plusieurs disciplines : relation Many2many.
    """
    _name = 'esmt.library.discipline'
    _description = "Discipline"
    _order = 'name, id'

    name = fields.Char(string="Discipline", required=True, translate=True)
    code = fields.Char(string="Code", required=True)
    active = fields.Boolean(default=True)
    resource_ids = fields.Many2many(
        'esmt.library.resource', 'esmt_library_resource_discipline_rel',
        'discipline_id', 'resource_id', string="Ressources",
    )

    _code_uniq = models.Constraint("UNIQUE (code)", "Le code de la discipline doit être unique.")
