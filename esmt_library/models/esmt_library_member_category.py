from odoo import fields, models


class EsmtLibraryMemberCategory(models.Model):
    """Catégorie d'usager : Étudiant, Enseignant, Chercheur, Personnel, Externe.

    Elle porte la politique de prêt (quota, durée) et le droit de
    téléchargement. Modifier la politique d'une catégorie s'applique
    immédiatement à tous ses usagers : c'est l'intérêt d'avoir une entité
    distincte plutôt qu'un simple champ de sélection sur l'usager.
    """
    _name = 'esmt.library.member.category'
    _description = "Catégorie d'usager"
    _order = 'sequence, name, id'

    name = fields.Char(string="Catégorie", required=True, translate=True)
    code = fields.Char(string="Code", required=True)
    sequence = fields.Integer(default=10)
    max_loans = fields.Integer(string="Emprunts simultanés max.", default=3)
    loan_duration = fields.Integer(string="Durée d'emprunt (jours)", default=14)
    max_reservations = fields.Integer(string="Réservations simultanées max.", default=2)
    can_download = fields.Boolean(
        string="Téléchargement autorisé", default=True,
        help="Autorise le téléchargement des ressources en libre accès.",
    )
    member_ids = fields.One2many('esmt.library.member', 'category_id', string="Usagers")
    active = fields.Boolean(default=True)

    _code_uniq = models.Constraint("UNIQUE (code)", "Le code de catégorie d'usager doit être unique.")
    _max_loans_positive = models.Constraint("CHECK (max_loans >= 0)", "Le quota d'emprunts ne peut pas être négatif.")
    _max_reservations_positive = models.Constraint(
        "CHECK (max_reservations >= 0)", "Le quota de réservations ne peut pas être négatif.",
    )
    _loan_duration_positive = models.Constraint("CHECK (loan_duration > 0)", "La durée d'emprunt doit être positive.")
