# ESMT Digital Library: Odoo 20 module

A complete digital library application for **Odoo 20 Community**: catalogue of
books, theses, courses and articles, secure PDF access, loans with licence limits,
reservation queue, access logs and a statistics dashboard.

Built by **Sid'Ahmed Maalainin** as a project at ESMT Dakar (École Supérieure
Multinationale des Télécommunications). The user interface is in French.

**Project page:** https://datamelainin.github.io/UPWORK/

**Live demo:** _link added after deployment_

| Account | Login | Password | What you can do |
|---|---|---|---|
| Librarian | `bibliothecaire` | `bibliothecaire` | Manage the catalogue, loans, reservations, members, reports |
| Student | `etudiant` | `etudiant` | Browse the catalogue, read files, borrow and reserve |

The demo database is reset regularly, so feel free to try everything.

## Screenshots

| Catalogue | Resource form |
|---|---|
| ![Catalogue (kanban, filters by category and type)](docs/screenshots/01-catalogue-kanban.png) | ![Resource form with access level and licences](docs/screenshots/03-resource-form.png) |

| Loans (late loans in red) | Dashboard |
|---|---|
| ![Current loans](docs/screenshots/04-loans.png) | ![Views, downloads and loans per month](docs/screenshots/06-dashboard-graph.png) |

| Pivot analysis | Access log |
|---|---|
| ![Activity by category](docs/screenshots/07-dashboard-pivot.png) | ![Who opened which file, when, from which IP](docs/screenshots/08-access-log.png) |

More in [docs/screenshots](docs/screenshots).

## Features

**Catalogue**
- 7 resource types: book, master's thesis, PhD thesis, report, journal, scientific article, course material
- Authors and contributors with roles (author, supervisor, ...), publishers, hierarchical categories, disciplines, coloured tags
- Automatic reference code (e.g. `ESMT-2026-00021`), draft / published workflow, change tracking in the chatter

**Access control**
- 4 access levels: open access, view only, restricted (loan required), confidential
- Access can be limited to some member categories (students, teachers, researchers, staff, external readers)
- Files are served by a dedicated controller that checks the rights first, then records every view and download (user, member, date, IP address)
- Allowed file formats and maximum file size are settings

**Circulation**
- Member cards with validity date and category quotas (maximum loans, loan duration, maximum reservations)
- Loans of restricted resources with a limited number of simultaneous licences
- Self-service for readers: borrow or reserve from "Mon espace"
- Reservation queue: when a licence is free, the next member is notified and has a few days to take it
- Wizard to extend several loans at once, PDF loan receipt (QWeb report)
- Two daily scheduled jobs: expire late loans, expire reservations not picked up

**Reporting**
- Dashboard (graph and pivot) built on a SQL view that combines views, downloads and loans

**Security**
- 3 user groups: Reader, Librarian, Administrator

## Technical highlights

- Odoo 20 APIs: `models.Constraint`, `BinaryBytes` for binary fields, `self.env._()` translations, `precompute` computed fields
- Business rules in Python constraints, with clear error messages
- Reporting model with `_auto = False` and an SQL view created in `init()`
- HTTP controller (`/esmt_library/file/<id>/view|download`) with access check and logging
- **25 automated tests** (access rules and circulation), all passing on Odoo 20

## Project structure

```
esmt_library/        the Odoo module
  models/            12 models + res.partner extension (resource, loan, reservation, member, file, access log, ...)
  views/             list, kanban, form, calendar, search views and menus
  report/            dashboard (SQL view) and PDF loan receipt
  wizard/            extend loans
  controllers/       secure file viewing and download
  security/          groups and access rights
  data/              sequences, member categories, categories, scheduled jobs, demo data
  tests/             automated tests
deploy/              Docker setup for the public demo (Odoo + PostgreSQL + Caddy HTTPS)
docs/screenshots/    screenshots
```

## Install the module

Copy the `esmt_library` folder into your addons path, then:

```bash
odoo -d mydb -i esmt_library --stop-after-init
# run the tests
odoo -d mydb_test -i esmt_library --test-enable --test-tags /esmt_library --stop-after-init
```

To put the full demo online on a server with Docker, see [deploy/DEPLOY.md](deploy/DEPLOY.md).

## License

LGPL-3
