from odoo import fields, models

CONTRIBUTION_ROLES = [
    ('author', "Auteur"),
    ('co_author', "Co-auteur"),
    ('supervisor', "Directeur / encadrant"),
    ('editor', "Éditeur scientifique"),
    ('translator', "Traducteur"),
    ('illustrator', "Illustrateur"),
]


class EsmtLibraryContribution(models.Model):
    """Association CONTRIBUER entre RESSOURCE et AUTEUR.

    En Merise, une association porteuse de données (ici le rôle et l'ordre
    de citation) devient une table à part entière dans le MLD. Dans Odoo,
    elle devient un modèle, et non un simple Many2many, précisément parce
    qu'elle porte des attributs.
    """
    _name = 'esmt.library.contribution'
    _description = "Contribution d'un auteur à une ressource"
    _order = 'resource_id, sequence, id'

    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, index=True, ondelete='cascade',
    )
    author_id = fields.Many2one(
        'esmt.library.author', string="Auteur", required=True, index=True, ondelete='restrict',
    )
    role = fields.Selection(CONTRIBUTION_ROLES, string="Rôle", required=True, default='author')
    sequence = fields.Integer(string="Ordre", default=10)

    _contribution_uniq = models.UniqueIndex(
        "(resource_id, author_id, role)", "Cet auteur a déjà ce rôle sur cette ressource.",
    )
