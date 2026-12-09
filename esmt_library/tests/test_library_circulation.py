from datetime import timedelta

from odoo.exceptions import UserError, ValidationError
from odoo.tests import tagged
from odoo.tools.binary import BinaryBytes

from .common import LibraryCommon


@tagged('post_install', '-at_install')
class TestLibraryCirculation(LibraryCommon):

    def test_resource_code_and_publication(self):
        self.assertTrue(self.open.code.startswith('ESMT-'), "La cote est générée par la séquence")
        self.assertEqual(self.open.state, 'published')
        empty = self.env['esmt.library.resource'].create({'name': 'Sans fichier', 'category_id': self.category.id})
        with self.assertRaises(UserError):
            empty.action_publish()

    def test_file_metadata_and_format(self):
        file = self.open.file_ids
        self.assertEqual(file.file_extension, 'pdf')
        self.assertEqual(file.mimetype, 'application/pdf')
        self.assertGreater(file.file_size, 0)
        with self.assertRaises(ValidationError):
            self.env['esmt.library.file'].create({
                'name': 'Exécutable', 'resource_id': self.open.id, 'file_name': 'virus.exe',
                'datas': BinaryBytes(b'MZ', filename='virus.exe'),
            })

    def test_loan_due_date_from_member_category(self):
        loan = self._borrow(self.member, self.restricted)
        self.assertEqual(loan.state, 'ongoing')
        self.assertEqual(loan.date_due, self._days(10))
        self.assertTrue(loan.name.startswith('EMP/'))
        self.assertEqual(self.restricted.available_license_count, 0)

    def test_open_resource_cannot_be_borrowed(self):
        with self.assertRaises(ValidationError):
            self._borrow(self.member, self.open)

    def test_license_limit(self):
        self._borrow(self.member, self.restricted)
        with self.assertRaises(ValidationError):
            self._borrow(self.member_2, self.restricted)

    def test_member_quota(self):
        resources = [self._create_resource(f'Restreint {i}', access_level='restricted') for i in range(3)]
        self._borrow(self.member, resources[0])
        self._borrow(self.member, resources[1])
        with self.assertRaises(ValidationError):
            self._borrow(self.member, resources[2])

    def test_expired_card_blocks_loan(self):
        self.member.date_expiry = self._days(-1)
        with self.assertRaises(ValidationError):
            self._borrow(self.member, self.restricted)

    def test_reservation_queue(self):
        loan = self._borrow(self.member, self.restricted)
        Reservation = self.env['esmt.library.reservation']
        reservation = Reservation.create({'member_id': self.member_2.id, 'resource_id': self.restricted.id})
        self.assertEqual(reservation.state, 'waiting')
        self.assertEqual(reservation.queue_position, 1)
        # La restitution libère la licence au profit du premier de la file.
        loan.action_return()
        self.assertEqual(reservation.state, 'available')
        self.assertEqual(reservation.date_expiry, self._days(3))
        # Tant que la réservation est disponible, la licence est bloquée pour les autres.
        with self.assertRaises(ValidationError):
            self._borrow(self.member, self.restricted)
        reservation.action_convert_to_loan()
        self.assertEqual(reservation.state, 'done')
        self.assertEqual(reservation.loan_id.state, 'ongoing')
        self.assertEqual(reservation.loan_id.member_id, self.member_2)

    def test_reservation_refused_when_license_free(self):
        with self.assertRaises(ValidationError):
            self.env['esmt.library.reservation'].create({'member_id': self.member.id, 'resource_id': self.restricted.id})

    def test_cron_expires_loans_and_reservations(self):
        loan = self._borrow(self.member, self.restricted)
        reservation = self.env['esmt.library.reservation'].create({
            'member_id': self.member_2.id, 'resource_id': self.restricted.id,
        })
        loan.write({'date_start': self._days(-11), 'date_due': self._days(-1)})
        self.assertTrue(loan.is_overdue)
        self.env['esmt.library.loan']._cron_expire_loans()
        self.assertEqual(loan.state, 'expired')
        self.assertEqual(reservation.state, 'available')
        reservation.date_expiry = self._days(-1)
        self.env['esmt.library.reservation']._cron_expire_reservations()
        self.assertEqual(reservation.state, 'expired')

    def test_extend_wizard(self):
        loan = self._borrow(self.member, self.restricted)
        due = loan.date_due
        wizard = self.env['esmt.library.loan.extend'].with_context(
            active_model='esmt.library.loan', active_ids=loan.ids,
        ).create({'days': 5, 'reason': 'Révisions'})
        self.assertEqual(wizard.loan_ids, loan)
        wizard.action_apply()
        self.assertEqual(loan.date_due, due + timedelta(days=5))
        self.assertEqual(loan.extension_count, 1)
        # Refus si un autre usager attend la ressource.
        self.env['esmt.library.reservation'].create({'member_id': self.member_2.id, 'resource_id': self.restricted.id})
        with self.assertRaises(UserError):
            wizard.action_apply()

    def test_activity_report(self):
        self._borrow(self.member, self.restricted)
        self.open.file_ids._library_log_access('view', self.member)
        self.open.file_ids._library_log_access('download', self.member)
        self.env.flush_all()
        report = self.env['esmt.library.activity.report'].search([
            ('resource_id', 'in', (self.open | self.restricted).ids),
        ])
        self.assertEqual(sorted(report.mapped('activity_type')), ['download', 'loan', 'view'])

    def test_category_hierarchy(self):
        child = self.env['esmt.library.category'].create({'name': 'Enfant', 'parent_id': self.category.id})
        self.assertEqual(child.complete_name, 'Catégorie test / Enfant')
        self._create_resource('Ressource enfant', category_id=child.id)
        self.assertEqual(self.category.resource_count, 3)
        # La boucle est refusée (contrôle natif de _parent_store et contrainte).
        with self.assertRaises(UserError):
            self.category.parent_id = child
