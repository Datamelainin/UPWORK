from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .common import LibraryCommon


@tagged('post_install', '-at_install')
class TestLibraryAccess(LibraryCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.consult = cls._create_resource('Cours en consultation', access_level='consult')
        cls.confidential = cls._create_resource('Rapport confidentiel', access_level='confidential')
        cls.draft = cls._create_resource('Brouillon', publish=False)
        cls.teachers_only = cls._create_resource('Réservé enseignants', access_level='open')
        cls.teachers_only.allowed_member_category_ids = cls.env['esmt.library.member.category'].create({
            'name': 'Enseignant test', 'code': 'T-ENS',
        })

    def test_reader_catalog_visibility(self):
        self.env.invalidate_all()
        visible = self.env['esmt.library.resource'].with_user(self.user_reader).search([
            ('category_id', '=', self.category.id),
        ])
        self.assertIn(self.open, visible)
        self.assertIn(self.consult, visible)
        self.assertIn(self.restricted, visible)
        self.assertNotIn(self.confidential, visible)
        self.assertNotIn(self.draft, visible)
        self.assertNotIn(self.teachers_only, visible)

    def test_reader_cannot_write_or_read_file_content(self):
        resource = self.open.with_user(self.user_reader)
        with self.assertRaises(AccessError):
            resource.name = 'Piratage'
        with self.assertRaises(AccessError):
            resource.file_ids.datas  # noqa: B018  champ réservé aux bibliothécaires

    def test_reader_sees_only_own_loans(self):
        own = self._borrow(self.member, self.restricted)
        other_resource = self._create_resource('Autre restreint', access_level='restricted')
        other = self._borrow(self.member_2, other_resource)
        self.env.invalidate_all()
        loans = self.env['esmt.library.loan'].with_user(self.user_reader).search([])
        self.assertIn(own, loans)
        self.assertNotIn(other, loans)

    def test_access_policy(self):
        open_file = self.open.file_ids.with_user(self.user_reader)
        self.assertEqual(open_file._library_check_access('download'), self.member)
        consult_file = self.consult.file_ids.with_user(self.user_reader)
        consult_file._library_check_access('view')
        with self.assertRaises(AccessError):
            consult_file._library_check_access('download')
        restricted_file = self.restricted.file_ids.with_user(self.user_reader)
        with self.assertRaises(AccessError):
            restricted_file._library_check_access('view')
        self._borrow(self.member, self.restricted)
        restricted_file._library_check_access('view')

    def test_external_member_cannot_download(self):
        self.member.category_id = self.cat_external
        with self.assertRaises(AccessError):
            self.open.file_ids.with_user(self.user_reader)._library_check_access('download')

    def test_reader_self_service(self):
        resource = self.restricted.with_user(self.user_reader)
        action = resource.action_borrow()
        loan = self.env['esmt.library.loan'].browse(action['res_id'])
        self.assertEqual(loan.member_id, self.member)
        self.assertEqual(loan.state, 'ongoing')
        # Le second lecteur ne peut que réserver.
        action = self.restricted.with_user(self.user_reader_2).action_reserve()
        reservation = self.env['esmt.library.reservation'].browse(action['res_id'])
        self.assertEqual(reservation.state, 'waiting')
        reservation.with_user(self.user_reader_2).action_cancel()
        self.assertEqual(reservation.state, 'cancelled')

    def test_reader_cannot_cancel_other_reservation(self):
        self._borrow(self.member, self.restricted)
        reservation = self.env['esmt.library.reservation'].create({
            'member_id': self.member_2.id, 'resource_id': self.restricted.id,
        })
        with self.assertRaises(AccessError):
            reservation.with_user(self.user_reader).action_cancel()

    def test_reader_cannot_jump_reservation_queue(self):
        """Régression : l'état et la date fournis par un lecteur sont ignorés."""
        self._borrow(self.member, self.restricted)
        reservation = self.env['esmt.library.reservation'].with_user(self.user_reader_2).create({
            'member_id': self.member_2.id, 'resource_id': self.restricted.id,
            'state': 'available', 'date_request': '2000-01-01 00:00:00',
        })
        self.assertEqual(reservation.state, 'waiting')
        self.assertGreater(reservation.date_request.year, 2000)

    def test_user_without_card(self):
        self.member.user_id = False
        with self.assertRaises(UserError):
            self.restricted.with_user(self.user_reader).action_borrow()

    def test_reader_sees_real_license_availability(self):
        """Régression : les compteurs ne doivent pas dépendre des droits du lecteur."""
        self._borrow(self.member_2, self.restricted)
        self.env.invalidate_all()
        resource = self.restricted.with_user(self.user_reader)
        self.assertEqual(resource.active_loan_count, 1)
        self.assertEqual(resource.available_license_count, 0)
