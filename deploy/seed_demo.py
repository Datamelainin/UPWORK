# Extra demo data for the public portfolio demo of esmt_library.
#
# The module already ships a small demo set (4 resources, 3 members, 1 loan).
# This script adds more resources, members, loans, reservations and access
# logs so the lists, kanban and dashboard look like a library in use.
# It does not change the module. Run it once, after installing the module:
#
#   docker compose run --rm -T odoo odoo shell -d <database> < seed_demo.py
#
# Running it a second time does nothing (it checks for its own marker).
import random
from datetime import datetime, timedelta

from odoo import fields
from odoo.fields import Command
from odoo.tools import file_open
from odoo.tools.binary import BinaryBytes

MARKER = "Introduction aux réseaux 5G NR"
random.seed(2026)

Resource = env['esmt.library.resource']
if Resource.with_context(active_test=False).search_count([('name', '=', MARKER)]):
    print("seed_demo: already applied, nothing to do.")
else:
    ref = env.ref
    today = fields.Date.context_today(Resource)

    def pdf(name):
        with file_open(f'esmt_library/static/demo/{name}', 'rb') as f:
            return f.read()

    PDFS = [pdf('odoo20_developpement.pdf'), pdf('memoire_5g.pdf'), pdf('cours_securite.pdf')]

    # --- Authors -----------------------------------------------------------
    Author = env['esmt.library.author']
    new_authors = Author.create([
        {'first_name': 'Awa', 'last_name': 'Ndiaye', 'institution': 'ESMT Dakar'},
        {'first_name': 'Mamadou', 'last_name': 'Diallo', 'institution': 'Université Cheikh Anta Diop'},
        {'first_name': 'Khady', 'last_name': 'Sy', 'institution': 'ESMT Dakar'},
        {'first_name': 'Jean-Pierre', 'last_name': 'Mendy', 'institution': 'Orange Labs Dakar'},
    ])
    authors = new_authors | ref('esmt_library.author_fall') | ref('esmt_library.author_sarr') | ref('esmt_library.author_ba')

    # --- Tags --------------------------------------------------------------
    Tag = env['esmt.library.tag']
    tag = {
        'odoo': ref('esmt_library.tag_odoo'), 'erp': ref('esmt_library.tag_erp'),
        '5g': ref('esmt_library.tag_5g'), 'sec': ref('esmt_library.tag_security'),
        'ia': Tag.create({'name': 'Intelligence artificielle', 'color': 5}),
        'fibre': Tag.create({'name': 'Fibre optique', 'color': 6}),
        'data': Tag.create({'name': 'Big Data', 'color': 7}),
    }

    def cat(x):
        return ref(f'esmt_library.category_{x}').id

    def disc(*xs):
        return [Command.set([ref(f'esmt_library.discipline_{x}').id for x in xs])]

    # --- Resources ---------------------------------------------------------
    # (title, subtitle, type, category, disciplines, tags, year, access, licenses, language, pages)
    specs = [
        (MARKER, "Architecture, interface radio et cœur de réseau", 'book', 'telecom_mobile',
         ('telecom',), ('5g',), 2025, 'open', 1, 'fr', 284),
        ("Propagation radio et bilan de liaison", "Support de cours Licence 3", 'course', 'telecom_transmission',
         ('telecom',), (), 2024, 'consult', 1, 'fr', 96),
        ("Machine learning pour la détection d'intrusions", None, 'thesis_master', 'it_security',
         ('security', 'data'), ('sec', 'ia'), 2025, 'restricted', 2, 'fr', 88),
        ("Conception d'un ERP pour PME sénégalaises avec Odoo", None, 'thesis_master', 'it_erp',
         ('computer_science', 'management'), ('odoo', 'erp'), 2026, 'restricted', 1, 'fr', 102),
        ("Revue africaine des télécommunications", "Numéro 12", 'journal', 'telecom',
         ('telecom', 'networks'), ('5g',), 2025, 'open', 1, 'fr', 64),
        ("Déploiement FTTH en Afrique de l'Ouest", "Rapport technique", 'report', 'telecom_transmission',
         ('networks',), ('fibre',), 2024, 'open', 1, 'fr', 54),
        ("Analyse de données avec Python", "Pandas, NumPy et visualisation", 'course', 'it_dev',
         ('data', 'computer_science'), ('data',), 2026, 'open', 1, 'fr', 140),
        ("Zero Trust Architecture for Campus Networks", None, 'article', 'it_security',
         ('security', 'networks'), ('sec',), 2025, 'consult', 1, 'en', 14),
        ("Gestion de projet agile en entreprise", "Scrum, Kanban et pilotage", 'book', 'management',
         ('management',), (), 2023, 'open', 1, 'fr', 210),
        ("Virtualisation des fonctions réseau (NFV)", "Étude de cas chez un opérateur", 'thesis_phd', 'telecom',
         ('networks', 'telecom'), (), 2024, 'restricted', 1, 'fr', 236),
        ("Big Data et villes intelligentes", None, 'report', 'it',
         ('data',), ('data', 'ia'), 2025, 'open', 1, 'fr', 48),
    ]
    publishers = [ref('esmt_library.publisher_pud'), ref('esmt_library.publisher_esmt')]
    resources = Resource.browse()
    for i, (name, sub, rtype, categ, discs, tags, year, access, lic, lang, pages) in enumerate(specs):
        vals = {
            'name': name, 'subtitle': sub, 'resource_type': rtype, 'category_id': cat(categ),
            'discipline_ids': disc(*discs), 'tag_ids': [Command.set([tag[t].id for t in tags])],
            'publication_year': year, 'access_level': access, 'license_count': lic,
            'language': lang, 'page_count': pages,
            'abstract': f"<p>{name}. Ressource de démonstration de la bibliothèque numérique.</p>",
            'contribution_ids': [Command.create({'author_id': authors[i % len(authors)].id, 'role': 'author'})],
        }
        if rtype in ('book', 'journal', 'report'):
            vals['publisher_id'] = publishers[i % 2].id
        if rtype.startswith('thesis'):
            vals['institution'] = 'ESMT Dakar'
            vals['contribution_ids'].append(Command.create({
                'author_id': authors[(i + 3) % len(authors)].id, 'role': 'supervisor', 'sequence': 2,
            }))
        res = Resource.create(vals)
        env['esmt.library.file'].create({
            'name': "Texte intégral", 'resource_id': res.id, 'file_name': f"document_{i + 1}.pdf",
            'datas': BinaryBytes(PDFS[i % 3], filename=f"document_{i + 1}.pdf"),
        })
        resources |= res
    resources.action_publish()

    # --- Members -----------------------------------------------------------
    Member = env['esmt.library.member']
    student = ref('esmt_library.member_category_student').id
    teacher = ref('esmt_library.member_category_teacher').id
    researcher = ref('esmt_library.member_category_researcher').id
    valid = today + timedelta(days=300)
    members = Member.create([
        {'name': 'Mariama SOW', 'registration_number': 'ESMT-2025-0188', 'category_id': student,
         'program': 'Master Cybersécurité', 'date_expiry': valid},
        {'name': 'Abdoulaye GUEYE', 'registration_number': 'ESMT-2024-0093', 'category_id': student,
         'program': 'Licence Réseaux et Télécoms', 'date_expiry': valid},
        {'name': 'Ndeye FAYE', 'registration_number': 'ESMT-2025-0211', 'category_id': student,
         'program': 'Master Data Science', 'date_expiry': valid},
        {'name': 'Pape DIOUF', 'registration_number': 'ESMT-2023-0047', 'category_id': student,
         'program': 'Licence Informatique', 'date_expiry': valid},
        {'name': 'Dr Awa NDIAYE', 'registration_number': 'ENS-0034', 'category_id': teacher,
         'program': 'Département Télécommunications', 'date_expiry': valid},
        {'name': 'Dr Mamadou DIALLO', 'registration_number': 'RCH-0007', 'category_id': researcher,
         'program': 'Laboratoire Réseaux', 'date_expiry': valid},
    ])
    all_members = members | ref('esmt_library.member_student') | ref('esmt_library.member_teacher')

    # --- Loans: history (returned), current, and one past due --------------
    Loan = env['esmt.library.loan']
    restricted = resources.filtered(lambda r: r.access_level == 'restricted')
    ml, erp, nfv = restricted[0], restricted[1], restricted[2]

    def loan(member, resource, days_ago, ret=False, due=None):
        rec = Loan.create({'member_id': member.id, 'resource_id': resource.id,
                           'date_start': today - timedelta(days=days_ago)})
        if due is not None:
            rec.date_due = due
        rec.action_confirm()
        if ret:
            rec.action_return()
            rec.date_return = rec.date_start + timedelta(days=ret)
        return rec

    # returned loans, spread over the last two months
    loan(members[0], ml, 55, ret=10)
    loan(members[1], erp, 48, ret=12)
    loan(members[2], nfv, 40, ret=20)
    loan(members[4], ml, 33, ret=9)
    loan(members[3], erp, 25, ret=6)
    loan(members[5], nfv, 18, ret=11)
    # current loans
    loan(members[2], ml, 4)
    loan(members[5], ml, 2)          # 2nd and last licence of the ML thesis
    loan(members[1], nfv, 6)
    loan(members[3], erp, 16, due=today - timedelta(days=2))   # past due

    # --- Reservations: queue on resources with no free licence -------------
    Reservation = env['esmt.library.reservation']
    Reservation.create({'member_id': members[0].id, 'resource_id': ml.id})
    Reservation.create({'member_id': members[4].id, 'resource_id': nfv.id})
    Reservation.create({'member_id': members[2].id, 'resource_id': erp.id})

    # --- Access logs: views and downloads over the last 60 days ------------
    Log = env['esmt.library.access.log']
    readable = (resources.filtered(lambda r: r.access_level in ('open', 'consult'))
                | ref('esmt_library.resource_odoo_book') | ref('esmt_library.resource_security_course'))
    logs = []
    for _ in range(420):
        res = random.choice(readable)
        member = random.choice(all_members)
        mode = 'view' if res.access_level == 'consult' or random.random() < 0.65 else 'download'
        when = datetime.now() - timedelta(days=random.randint(0, 59), hours=random.randint(0, 10),
                                          minutes=random.randint(0, 59))
        logs.append({
            'file_id': res.file_ids[:1].id, 'resource_id': res.id, 'member_id': member.id,
            'user_id': env.uid, 'access_type': mode, 'access_date': when,
            'ip_address': f"10.20.{random.randint(1, 30)}.{random.randint(2, 250)}",
        })
    Log.create(logs)

    env.cr.commit()
    print(f"seed_demo: added {len(resources)} resources, {len(members)} members, "
          f"{Loan.search_count([])} loans in total, {len(logs)} access logs.")
