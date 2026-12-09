from odoo import fields, models
from odoo.tools import SQL, drop_view_if_exists


class EsmtLibraryActivityReport(models.Model):
    """Analyse d'activité : vue SQL qui unifie consultations,
    téléchargements et emprunts dans une seule table d'analyse.

    _auto = False : Odoo ne crée pas de table ; la méthode init() crée une
    vue PostgreSQL. Le modèle est en lecture seule et alimente les vues
    graphique et tableau croisé du tableau de bord.
    """
    _name = 'esmt.library.activity.report'
    _description = "Analyse de l'activité de la bibliothèque"
    _auto = False
    _order = 'date desc, id desc'

    date = fields.Date(string="Date", readonly=True)
    activity_type = fields.Selection(
        [('view', "Consultation"), ('download', "Téléchargement"), ('loan', "Emprunt")],
        string="Activité", readonly=True,
    )
    resource_id = fields.Many2one('esmt.library.resource', string="Ressource", readonly=True)
    resource_type = fields.Selection(
        selection=lambda self: self.env['esmt.library.resource']._fields['resource_type'].selection,
        string="Type de ressource", readonly=True,
    )
    category_id = fields.Many2one('esmt.library.category', string="Catégorie documentaire", readonly=True)
    member_id = fields.Many2one('esmt.library.member', string="Usager", readonly=True)
    member_category_id = fields.Many2one('esmt.library.member.category', string="Catégorie d'usager", readonly=True)
    nbr = fields.Integer(string="Nombre", readonly=True, aggregator='sum')

    def init(self):
        drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(SQL(
            """
            CREATE OR REPLACE VIEW %(table)s AS (
                SELECT row_number() OVER (ORDER BY act.date, act.activity_type) AS id, act.*
                  FROM (
                    SELECT log.access_date::date AS date,
                           log.access_type        AS activity_type,
                           log.resource_id,
                           res.resource_type,
                           res.category_id,
                           log.member_id,
                           mem.category_id        AS member_category_id,
                           1                      AS nbr
                      FROM esmt_library_access_log log
                      JOIN esmt_library_resource res ON res.id = log.resource_id
                 LEFT JOIN esmt_library_member mem ON mem.id = log.member_id
                 UNION ALL
                    SELECT loan.date_start         AS date,
                           'loan'                  AS activity_type,
                           loan.resource_id,
                           res.resource_type,
                           res.category_id,
                           loan.member_id,
                           mem.category_id         AS member_category_id,
                           1                       AS nbr
                      FROM esmt_library_loan loan
                      JOIN esmt_library_resource res ON res.id = loan.resource_id
                      JOIN esmt_library_member mem ON mem.id = loan.member_id
                     WHERE loan.state NOT IN ('draft', 'cancelled')
                  ) act
            )
            """,
            table=SQL.identifier(self._table),
        ))
