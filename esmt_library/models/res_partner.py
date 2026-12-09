from odoo import fields, models


class ResPartner(models.Model):
    """Extension du contact natif pour représenter les éditeurs.

    Une maison d'édition possède une adresse, un site web, un téléphone :
    tout cela existe déjà dans res.partner. On ajoute seulement un
    indicateur et la relation inverse vers les ressources, plutôt que de
    créer un modèle "éditeur" qui dupliquerait les coordonnées.
    """
    _inherit = 'res.partner'

    is_library_publisher = fields.Boolean(string="Éditeur (bibliothèque)")
    library_resource_ids = fields.One2many('esmt.library.resource', 'publisher_id', string="Ressources publiées")
    library_resource_count = fields.Integer(string="Nombre de publications", compute='_compute_library_resource_count')

    def _compute_library_resource_count(self):
        groups = self.env['esmt.library.resource']._read_group(
            [('publisher_id', 'in', self.ids)], ['publisher_id'], ['__count'],
        )
        counts = {partner.id: count for partner, count in groups}
        for partner in self:
            partner.library_resource_count = counts.get(partner.id, 0)

    def action_view_library_resources(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.env._("Ressources publiées"),
            'res_model': 'esmt.library.resource',
            'view_mode': 'kanban,list,form',
            'domain': [('publisher_id', '=', self.id)],
            'context': {'default_publisher_id': self.id},
        }
