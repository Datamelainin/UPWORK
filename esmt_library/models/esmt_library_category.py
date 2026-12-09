from odoo import api, fields, models
from odoo.exceptions import ValidationError


class EsmtLibraryCategory(models.Model):
    """Catégorie documentaire hiérarchique (domaine > sous-domaine > ...).

    Exemple : Réseaux et Télécommunications > Réseaux mobiles > 5G.
    La hiérarchie utilise le mécanisme natif `_parent_store` d'Odoo, qui
    maintient la colonne `parent_path` et rend les recherches `child_of`
    très rapides.
    """
    _name = 'esmt.library.category'
    _description = "Catégorie documentaire"
    _parent_name = 'parent_id'
    _parent_store = True
    _rec_name = 'complete_name'
    _order = 'complete_name, id'

    name = fields.Char(string="Nom", required=True, translate=True)
    code = fields.Char(string="Code")
    complete_name = fields.Char(
        string="Nom complet", compute='_compute_complete_name',
        recursive=True, store=True,
    )
    parent_id = fields.Many2one(
        'esmt.library.category', string="Catégorie parente",
        index=True, ondelete='restrict',
    )
    parent_path = fields.Char(index=True)
    child_ids = fields.One2many('esmt.library.category', 'parent_id', string="Sous-catégories")
    description = fields.Text(string="Description")
    resource_ids = fields.One2many('esmt.library.resource', 'category_id', string="Ressources")
    resource_count = fields.Integer(string="Nombre de ressources", compute='_compute_resource_count')
    active = fields.Boolean(default=True)

    _code_uniq = models.UniqueIndex("(code) WHERE code IS NOT NULL", "Ce code de catégorie existe déjà.")

    @api.depends('name', 'parent_id.complete_name')
    def _compute_complete_name(self):
        for category in self:
            if category.parent_id:
                category.complete_name = f"{category.parent_id.complete_name} / {category.name}"
            else:
                category.complete_name = category.name

    def _compute_resource_count(self):
        # Un seul GROUP BY pour tout le recordset (pas de requête par ligne).
        groups = self.env['esmt.library.resource']._read_group(
            [('category_id', 'child_of', self.ids)], ['category_id'], ['__count'],
        )
        for category in self:
            # Total de la catégorie et de ses descendantes : parent_path
            # vaut par exemple "1/4/9/", donc une descendante a un
            # parent_path qui commence par celui de la catégorie.
            category.resource_count = sum(
                count for cat, count in groups
                if cat.parent_path.startswith(category.parent_path or '')
            ) if category.parent_path else 0

    @api.constrains('parent_id')
    def _check_parent_id(self):
        if self._has_cycle():
            raise ValidationError(self.env._("Une catégorie ne peut pas être sa propre ancêtre."))
