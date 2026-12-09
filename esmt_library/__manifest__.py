# Part of the ESMT Odoo 20 course. License LGPL-3.
{
    'name': "Bibliothèque numérique ESMT",
    'version': '20.0.1.0.0',
    'category': 'Productivity/Library',
    'sequence': 1,
    'summary': "Catalogue, documents numériques, emprunts, réservations et statistiques",
    'description': """
Bibliothèque numérique de l'ESMT
================================
Gestion des ressources documentaires numériques de l'École Supérieure
Multinationale des Télécommunications de Dakar : ouvrages, mémoires,
thèses, rapports, revues, articles et supports pédagogiques ; auteurs,
éditeurs, catégories et disciplines ; usagers ; fichiers numériques ;
emprunts et réservations des ressources à accès restreint ; contrôle et
journalisation des consultations et téléchargements ; statistiques.
    """,
    'author': "Sid'Ahmed maalainin",
    'website': 'https://www.esmt.sn',
    'license': 'LGPL-3',
    'depends': ['mail'],
    'data': [
        # 1. Sécurité : groupes d'abord, droits ensuite
        'security/esmt_library_security.xml',
        'security/ir.access.csv',
        # 2. Données initiales
        'data/esmt_library_data.xml',
        'data/ir_cron_data.xml',
        # 3. Vues, assistants, rapports
        'views/esmt_library_category_views.xml',
        'views/esmt_library_discipline_views.xml',
        'views/esmt_library_tag_views.xml',
        'views/esmt_library_author_views.xml',
        'views/res_partner_views.xml',
        'views/esmt_library_member_category_views.xml',
        'views/esmt_library_member_views.xml',
        'views/esmt_library_file_views.xml',
        'views/esmt_library_resource_views.xml',
        'wizard/esmt_library_loan_extend_views.xml',
        'views/esmt_library_loan_views.xml',
        'views/esmt_library_reservation_views.xml',
        'views/esmt_library_access_log_views.xml',
        'report/esmt_library_activity_report_views.xml',
        'report/esmt_library_loan_reports.xml',
        'report/esmt_library_loan_templates.xml',
        # 4. Menus en dernier : ils référencent les actions
        'views/esmt_library_menus.xml',
    ],
    'demo': [
        'data/esmt_library_demo.xml',
    ],
    'application': True,
}
