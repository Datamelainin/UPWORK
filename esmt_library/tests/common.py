from datetime import timedelta

from odoo import fields
from odoo.fields import Command
from odoo.tests import TransactionCase, new_test_user
from odoo.tools.binary import BinaryBytes

PDF_BYTES = b"%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF"


class LibraryCommon(TransactionCase):
    """Jeu de données partagé par les classes de tests.

    Construit une fois par classe (setUpClass) ; chaque test s'exécute dans
    un point de sauvegarde annulé à la fin, les tests restent indépendants.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.today = fields.Date.context_today(cls.env['esmt.library.loan'])
        cls.user_reader = new_test_user(cls.env, login='lecteur_test', groups='esmt_library.group_library_reader')
        cls.user_reader_2 = new_test_user(cls.env, login='lecteur_test_2', groups='esmt_library.group_library_reader')
        cls.user_librarian = new_test_user(cls.env, login='biblio_test', groups='esmt_library.group_library_librarian')

        cls.cat_student = cls.env['esmt.library.member.category'].create({
            'name': 'Étudiant test', 'code': 'T-ETU', 'max_loans': 2, 'loan_duration': 10, 'max_reservations': 1,
        })
        cls.cat_external = cls.env['esmt.library.member.category'].create({
            'name': 'Externe test', 'code': 'T-EXT', 'can_download': False,
        })
        cls.member = cls.env['esmt.library.member'].create({
            'name': 'Lecteur Test', 'category_id': cls.cat_student.id, 'user_id': cls.user_reader.id,
        })
        cls.member_2 = cls.env['esmt.library.member'].create({
            'name': 'Lecteur Test 2', 'category_id': cls.cat_student.id, 'user_id': cls.user_reader_2.id,
        })
        cls.category = cls.env['esmt.library.category'].create({'name': 'Catégorie test'})
        cls.restricted = cls._create_resource('Mémoire restreint', access_level='restricted', license_count=1)
        cls.open = cls._create_resource('Livre libre', access_level='open')

    @classmethod
    def _create_resource(cls, name, publish=True, **values):
        resource = cls.env['esmt.library.resource'].create({
            'name': name,
            'category_id': cls.category.id,
            'file_ids': [Command.create({
                'name': 'Texte intégral',
                'file_name': 'document.pdf',
                'datas': BinaryBytes(PDF_BYTES, filename='document.pdf'),
            })],
            **values,
        })
        if publish:
            resource.action_publish()
        return resource

    def _borrow(self, member, resource):
        loan = self.env['esmt.library.loan'].create({'member_id': member.id, 'resource_id': resource.id})
        loan.action_confirm()
        return loan

    def _days(self, n):
        return self.today + timedelta(days=n)
