# Module Odoo 20 `esmt_library` : code source complet

Bibliothèque numérique de l'ESMT. Module installé et testé sur Odoo 20 Community (branche 20.0, Python 3.13, PostgreSQL 16) : 22 tests automatisés au vert.

## Installation

```bash
# Copier le dossier esmt_library dans le chemin des modules (addons_path), puis :
./venv/bin/python src/odoo-bin -c odoo.conf -d biblio -i esmt_library --stop-after-init
# Tests :
./venv/bin/python src/odoo-bin -c odoo.conf -d biblio_test -i esmt_library --test-tags /esmt_library --stop-after-init
```

Pour reconstituer le module à partir de ce fichier, créez chaque fichier ci-dessous à son chemin, avec le contenu du bloc de code qui le suit. Les fichiers binaires (icône et PDF de démonstration) ne sont pas reproduits : ils sont fournis dans l'archive `esmt_library_odoo20.zip`.

## Arborescence

```
esmt_library
esmt_library/__init__.py
esmt_library/__manifest__.py
esmt_library/controllers
esmt_library/controllers/__init__.py
esmt_library/controllers/library_file.py
esmt_library/data
esmt_library/data/esmt_library_data.xml
esmt_library/data/esmt_library_demo.xml
esmt_library/data/ir_cron_data.xml
esmt_library/models
esmt_library/models/__init__.py
esmt_library/models/esmt_library_access_log.py
esmt_library/models/esmt_library_author.py
esmt_library/models/esmt_library_category.py
esmt_library/models/esmt_library_contribution.py
esmt_library/models/esmt_library_discipline.py
esmt_library/models/esmt_library_file.py
esmt_library/models/esmt_library_loan.py
esmt_library/models/esmt_library_member.py
esmt_library/models/esmt_library_member_category.py
esmt_library/models/esmt_library_reservation.py
esmt_library/models/esmt_library_resource.py
esmt_library/models/esmt_library_tag.py
esmt_library/models/res_partner.py
esmt_library/report
esmt_library/report/__init__.py
esmt_library/report/esmt_library_activity_report.py
esmt_library/report/esmt_library_activity_report_views.xml
esmt_library/report/esmt_library_loan_reports.xml
esmt_library/report/esmt_library_loan_templates.xml
esmt_library/security
esmt_library/security/esmt_library_security.xml
esmt_library/security/ir.access.csv
esmt_library/static
esmt_library/static/demo
esmt_library/static/demo/cours_securite.pdf
esmt_library/static/demo/memoire_5g.pdf
esmt_library/static/demo/odoo20_developpement.pdf
esmt_library/static/description
esmt_library/static/description/icon.png
esmt_library/tests
esmt_library/tests/__init__.py
esmt_library/tests/common.py
esmt_library/tests/test_library_access.py
esmt_library/tests/test_library_circulation.py
esmt_library/views
esmt_library/views/esmt_library_access_log_views.xml
esmt_library/views/esmt_library_author_views.xml
esmt_library/views/esmt_library_category_views.xml
esmt_library/views/esmt_library_discipline_views.xml
esmt_library/views/esmt_library_file_views.xml
esmt_library/views/esmt_library_loan_views.xml
esmt_library/views/esmt_library_member_category_views.xml
esmt_library/views/esmt_library_member_views.xml
esmt_library/views/esmt_library_menus.xml
esmt_library/views/esmt_library_reservation_views.xml
esmt_library/views/esmt_library_resource_views.xml
esmt_library/views/esmt_library_tag_views.xml
esmt_library/views/res_partner_views.xml
esmt_library/wizard
esmt_library/wizard/__init__.py
esmt_library/wizard/esmt_library_loan_extend.py
esmt_library/wizard/esmt_library_loan_extend_views.xml
```

## Fichiers

### `esmt_library/__manifest__.py`

```python
# Part of the ESMT Odoo 20 course. License LGPL-3.
{
    'name': "Bibliothèque numérique ESMT",
    'version': '20.0.1.0.0',
    'category': 'Productivity/Library',
    'sequence': 15,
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
    'author': "ESMT Dakar - Cours Odoo 20",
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
```

### `esmt_library/__init__.py`

```python
from . import controllers
from . import models
from . import report
from . import wizard
```

### `esmt_library/models/__init__.py`

```python
# L'ordre compte : un modèle référencé par un champ relationnel doit
# simplement exister dans le registre au moment du chargement complet,
# mais un ordre "référentiels d'abord, transactions ensuite" reste plus lisible.
from . import esmt_library_category
from . import esmt_library_discipline
from . import esmt_library_tag
from . import esmt_library_author
from . import res_partner
from . import esmt_library_member_category
from . import esmt_library_member
from . import esmt_library_resource
from . import esmt_library_contribution
from . import esmt_library_file
from . import esmt_library_loan
from . import esmt_library_reservation
from . import esmt_library_access_log
```

### `esmt_library/models/esmt_library_access_log.py`

```python
from odoo import fields, models


class EsmtLibraryAccessLog(models.Model):
    """Journal des consultations et téléchargements.

    Chaque ligne est écrite par le contrôleur, en sudo, au moment où le
    fichier est servi. Le journal est en lecture seule pour le personnel :
    une trace d'audit ne se modifie pas.
    """
    _name = 'esmt.library.access.log'
    _description = "Journal des accès"
    _order = 'access_date desc, id desc'

    access_date = fields.Datetime(string="Date", required=True, default=fields.Datetime.now, readonly=True, index=True)
    access_type = fields.Selection(
        [('view', "Consultation"), ('download', "Téléchargement")], string="Type d'accès", required=True, readonly=True,
    )
    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, readonly=True, index=True, ondelete='cascade',
    )
    file_id = fields.Many2one('esmt.library.file', string="Fichier", readonly=True, ondelete='set null')
    member_id = fields.Many2one('esmt.library.member', string="Usager", readonly=True, ondelete='set null')
    member_category_id = fields.Many2one(related='member_id.category_id', store=True, string="Catégorie d'usager")
    category_id = fields.Many2one(related='resource_id.category_id', store=True, string="Catégorie documentaire")
    resource_type = fields.Selection(related='resource_id.resource_type', store=True)
    user_id = fields.Many2one('res.users', string="Utilisateur", readonly=True, ondelete='set null')
    ip_address = fields.Char(string="Adresse IP", readonly=True)
```

### `esmt_library/models/esmt_library_author.py`

```python
from odoo import api, fields, models


class EsmtLibraryAuthor(models.Model):
    """Auteur ou contributeur (auteur, directeur de mémoire, traducteur...).

    Le rôle n'est pas porté par l'auteur mais par l'association
    CONTRIBUER (modèle esmt.library.contribution) : une même personne peut
    être auteur d'un ouvrage et directrice d'un mémoire.
    """
    _name = 'esmt.library.author'
    _description = "Auteur / contributeur"
    _order = 'last_name, first_name, id'

    first_name = fields.Char(string="Prénom")
    last_name = fields.Char(string="Nom", required=True)
    name = fields.Char(string="Nom complet", compute='_compute_name', store=True, index='trigram')
    email = fields.Char(string="Courriel")
    institution = fields.Char(string="Institution de rattachement")
    orcid = fields.Char(string="ORCID", help="Identifiant chercheur, ex. 0000-0002-1825-0097")
    biography = fields.Html(string="Biographie")
    contribution_ids = fields.One2many('esmt.library.contribution', 'author_id', string="Contributions")
    resource_count = fields.Integer(string="Ressources", compute='_compute_resource_count')
    active = fields.Boolean(default=True)

    _orcid_uniq = models.UniqueIndex("(orcid) WHERE orcid IS NOT NULL", "Cet ORCID est déjà attribué.")

    @api.depends('first_name', 'last_name')
    def _compute_name(self):
        for author in self:
            author.name = " ".join(filter(None, [author.first_name, (author.last_name or '').upper()]))

    @api.depends('contribution_ids.resource_id')
    def _compute_resource_count(self):
        for author in self:
            author.resource_count = len(author.contribution_ids.resource_id)

    def action_view_resources(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.env._("Ressources de %s", self.name),
            'res_model': 'esmt.library.resource',
            'view_mode': 'kanban,list,form',
            'domain': [('contribution_ids.author_id', '=', self.id)],
        }
```

### `esmt_library/models/esmt_library_category.py`

```python
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class EsmtLibraryCategory(models.Model):
    """Catégorie documentaire hiérarchique (domaine > sous-domaine > ...).

    Exemple : Réseaux et Télécommunications > Réseaux mobiles > 5G.
    La hiérarchie utilise le mécanisme natif `_parent_store` d'Odoo, qui
    maintient la colonne `parent_path` et rend les recherches `child_of`
    très rapides.
    """
    _name = 'esmt.library.category'
    _description = "Catégorie documentaire"
    _parent_name = 'parent_id'
    _parent_store = True
    _rec_name = 'complete_name'
    _order = 'complete_name, id'

    name = fields.Char(string="Nom", required=True, translate=True)
    code = fields.Char(string="Code")
    complete_name = fields.Char(
        string="Nom complet", compute='_compute_complete_name',
        recursive=True, store=True,
    )
    parent_id = fields.Many2one(
        'esmt.library.category', string="Catégorie parente",
        index=True, ondelete='restrict',
    )
    parent_path = fields.Char(index=True)
    child_ids = fields.One2many('esmt.library.category', 'parent_id', string="Sous-catégories")
    description = fields.Text(string="Description")
    resource_ids = fields.One2many('esmt.library.resource', 'category_id', string="Ressources")
    resource_count = fields.Integer(string="Nombre de ressources", compute='_compute_resource_count')
    active = fields.Boolean(default=True)

    _code_uniq = models.UniqueIndex("(code) WHERE code IS NOT NULL", "Ce code de catégorie existe déjà.")

    @api.depends('name', 'parent_id.complete_name')
    def _compute_complete_name(self):
        for category in self:
            if category.parent_id:
                category.complete_name = f"{category.parent_id.complete_name} / {category.name}"
            else:
                category.complete_name = category.name

    def _compute_resource_count(self):
        # Un seul GROUP BY pour tout le recordset (pas de requête par ligne).
        groups = self.env['esmt.library.resource']._read_group(
            [('category_id', 'child_of', self.ids)], ['category_id'], ['__count'],
        )
        for category in self:
            # Total de la catégorie et de ses descendantes : parent_path
            # vaut par exemple "1/4/9/", donc une descendante a un
            # parent_path qui commence par celui de la catégorie.
            category.resource_count = sum(
                count for cat, count in groups
                if cat.parent_path.startswith(category.parent_path or '')
            ) if category.parent_path else 0

    @api.constrains('parent_id')
    def _check_parent_id(self):
        if self._has_cycle():
            raise ValidationError(self.env._("Une catégorie ne peut pas être sa propre ancêtre."))
```

### `esmt_library/models/esmt_library_contribution.py`

```python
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
```

### `esmt_library/models/esmt_library_discipline.py`

```python
from odoo import fields, models


class EsmtLibraryDiscipline(models.Model):
    """Discipline scientifique (Informatique, Télécommunications, Management...).

    Une ressource peut relever de plusieurs disciplines : relation Many2many.
    """
    _name = 'esmt.library.discipline'
    _description = "Discipline"
    _order = 'name, id'

    name = fields.Char(string="Discipline", required=True, translate=True)
    code = fields.Char(string="Code", required=True)
    active = fields.Boolean(default=True)
    resource_ids = fields.Many2many(
        'esmt.library.resource', 'esmt_library_resource_discipline_rel',
        'discipline_id', 'resource_id', string="Ressources",
    )

    _code_uniq = models.Constraint("UNIQUE (code)", "Le code de la discipline doit être unique.")
```

### `esmt_library/models/esmt_library_file.py`

```python
import os

from odoo import api, fields, models
from odoo.exceptions import ValidationError

DEFAULT_ALLOWED_EXTENSIONS = 'pdf,epub,docx,pptx,xlsx,odt,mp4,mp3,zip'
DEFAULT_MAX_SIZE_MB = 50


class EsmtLibraryFile(models.Model):
    """Fichier numérique rattaché à une ressource (PDF, EPUB, vidéo...).

    Le contenu est un champ Binary stocké en pièce jointe (ir.attachment,
    comportement par défaut) : Odoo le range dans le filestore et non dans
    la table. Le champ est restreint au groupe Bibliothécaire : un lecteur
    ne peut jamais lire le contenu directement par l'ORM ou par RPC. Il
    passe obligatoirement par le contrôleur /esmt_library/file/..., qui
    applique la politique d'accès et journalise l'opération.
    """
    _name = 'esmt.library.file'
    _description = "Fichier numérique"
    _order = 'resource_id, sequence, id'

    name = fields.Char(string="Libellé", required=True)
    sequence = fields.Integer(default=10)
    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, index=True, ondelete='cascade',
    )
    datas = fields.Binary(string="Fichier", required=True, groups='esmt_library.group_library_librarian')
    file_name = fields.Char(string="Nom du fichier")
    file_extension = fields.Char(string="Format", compute='_compute_file_extension', store=True)
    file_size = fields.Integer(string="Taille (octets)", compute='_compute_file_metadata', store=True, compute_sudo=True)
    mimetype = fields.Char(string="Type MIME", compute='_compute_file_metadata', store=True, compute_sudo=True)
    version = fields.Char(string="Version", default='1.0')
    is_main = fields.Boolean(string="Fichier principal", default=True)
    description = fields.Text(string="Description")
    access_level = fields.Selection(related='resource_id.access_level')

    @api.depends('file_name')
    def _compute_file_extension(self):
        for file in self:
            extension = os.path.splitext(file.file_name or '')[1]
            file.file_extension = extension.lstrip('.').lower() or False

    @api.depends('datas')
    def _compute_file_metadata(self):
        for file in self:
            # Odoo 20 : la valeur d'un champ Binary est un objet BinaryValue
            # (contenu brut, type MIME, nom), et non plus une chaîne base64.
            value = file.datas
            file.file_size = len(value.content) if value else 0
            file.mimetype = value.mimetype if value else False

    @api.constrains('file_name', 'file_size')
    def _check_file(self):
        params = self.env['ir.config_parameter'].sudo()
        allowed = params.get_str('esmt_library.allowed_extensions', DEFAULT_ALLOWED_EXTENSIONS)
        allowed = {ext.strip().lower() for ext in allowed.split(',') if ext.strip()}
        max_size_mb = params.get_int('esmt_library.max_file_size_mb', DEFAULT_MAX_SIZE_MB)
        for file in self:
            if file.file_extension not in allowed:
                raise ValidationError(self.env._(
                    "Le format « %(ext)s » n'est pas autorisé. Formats acceptés : %(allowed)s.",
                    ext=file.file_extension or '?', allowed=", ".join(sorted(allowed)),
                ))
            if max_size_mb and file.file_size > max_size_mb * 1024 * 1024:
                raise ValidationError(self.env._(
                    "Le fichier dépasse la taille maximale autorisée (%s Mo).", max_size_mb,
                ))

    # ------------------------------------------------------------ Accès
    def _library_check_access(self, mode):
        self.ensure_one()
        return self.resource_id._library_check_access(mode)

    def _library_log_access(self, mode, member, ip_address=None):
        """Trace une consultation ou un téléchargement (appelé en sudo)."""
        self.ensure_one()
        return self.env['esmt.library.access.log'].sudo().create({
            'file_id': self.id,
            'resource_id': self.resource_id.id,
            'member_id': member.id,
            'user_id': self.env.uid,
            'access_type': mode,
            'ip_address': ip_address,
        })

    def action_open_view(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_url', 'url': f'/esmt_library/file/{self.id}/view', 'target': 'new'}

    def action_download(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_url', 'url': f'/esmt_library/file/{self.id}/download', 'target': 'self'}
```

### `esmt_library/models/esmt_library_loan.py`

```python
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

LOAN_STATES = [
    ('draft', "Brouillon"),
    ('ongoing', "En cours"),
    ('returned', "Restitué"),
    ('expired', "Expiré"),
    ('cancelled', "Annulé"),
]


class EsmtLibraryLoan(models.Model):
    """Emprunt numérique d'une ressource à accès restreint.

    Un emprunt numérique ne déplace aucun objet : il ouvre un droit de
    consultation pendant une durée limitée et consomme une licence. À
    l'échéance, la tâche planifiée le passe à « Expiré », ce qui révoque
    l'accès et libère la licence pour la réservation suivante.
    """
    _name = 'esmt.library.loan'
    _description = "Emprunt"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_start desc, id desc'

    name = fields.Char(
        string="Référence", required=True, copy=False, readonly=True,
        default=lambda self: self.env._("Nouveau"),
    )
    member_id = fields.Many2one(
        'esmt.library.member', string="Usager", required=True, index=True, ondelete='restrict', tracking=True,
    )
    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, index=True, ondelete='restrict', tracking=True,
        domain=[('access_level', '=', 'restricted'), ('state', '=', 'published')],
    )
    date_start = fields.Date(string="Date de début", required=True, default=fields.Date.context_today, tracking=True)
    date_due = fields.Date(
        string="Échéance", compute='_compute_date_due', store=True, readonly=False, precompute=True,
        required=True, tracking=True,
    )
    date_return = fields.Date(string="Date de restitution", readonly=True, copy=False)
    state = fields.Selection(LOAN_STATES, string="État", default='draft', required=True, tracking=True, copy=False)
    is_overdue = fields.Boolean(string="Échéance dépassée", compute='_compute_is_overdue')
    extension_count = fields.Integer(string="Prolongations", readonly=True, copy=False)

    _dates_check = models.Constraint("CHECK (date_due >= date_start)", "L'échéance doit suivre la date de début.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', self.env._("Nouveau")) == self.env._("Nouveau"):
                vals['name'] = self.env['ir.sequence'].next_by_code('esmt.library.loan')
        return super().create(vals_list)

    @api.depends('date_start', 'member_id.category_id.loan_duration')
    def _compute_date_due(self):
        for loan in self:
            duration = loan.member_id.category_id.loan_duration or 14
            loan.date_due = (loan.date_start or fields.Date.context_today(loan)) + timedelta(days=duration)

    @api.depends('date_due', 'state')
    def _compute_is_overdue(self):
        today = fields.Date.context_today(self)
        for loan in self:
            loan.is_overdue = loan.state == 'ongoing' and loan.date_due < today

    # ----------------------------------------------------------- Contraintes
    @api.constrains('state', 'member_id', 'resource_id')
    def _check_loan_rules(self):
        """Règles de gestion RG-E1 à RG-E5, vérifiées à l'activation."""
        for loan in self.filtered(lambda l: l.state == 'ongoing'):
            resource, member = loan.resource_id, loan.member_id
            if resource.access_level != 'restricted':
                raise ValidationError(self.env._(
                    "Seules les ressources à accès restreint s'empruntent ; « %s » est directement accessible.",
                    resource.name,
                ))
            if resource.state != 'published':
                raise ValidationError(self.env._("La ressource « %s » n'est pas publiée.", resource.name))
            if not member.is_card_valid:
                raise ValidationError(self.env._("La carte de l'usager %s n'est plus valide.", member.name))
            if resource.allowed_member_category_ids and member.category_id not in resource.allowed_member_category_ids:
                raise ValidationError(self.env._(
                    "La catégorie « %(cat)s » n'est pas autorisée pour cette ressource.", cat=member.category_id.name,
                ))
            ongoing = self.search([('state', '=', 'ongoing')])
            same = ongoing.filtered(lambda l: l.member_id == member and l.resource_id == resource)
            if len(same) > 1:
                raise ValidationError(self.env._("%s a déjà un emprunt en cours pour cette ressource.", member.name))
            if len(ongoing.filtered(lambda l: l.member_id == member)) > member.category_id.max_loans:
                raise ValidationError(self.env._(
                    "Quota atteint : %(cat)s limite les emprunts simultanés à %(max)s.",
                    cat=member.category_id.name, max=member.category_id.max_loans,
                ))
            # Une réservation « Disponible » bloque une licence pour son
            # titulaire : elle compte comme un emprunt pour les autres.
            held = self.env['esmt.library.reservation'].sudo().search_count([
                ('resource_id', '=', resource.id), ('state', '=', 'available'), ('member_id', '!=', member.id),
            ])
            if len(ongoing.filtered(lambda l: l.resource_id == resource)) + held > resource.license_count:
                raise ValidationError(self.env._(
                    "Aucune licence disponible pour « %s ». Vous pouvez la réserver.", resource.name,
                ))

    # --------------------------------------------------------------- Actions
    def action_confirm(self):
        if self.filtered(lambda l: l.state != 'draft'):
            raise UserError(self.env._("Seul un emprunt en brouillon peut être activé."))
        self.state = 'ongoing'

    def action_return(self):
        if self.filtered(lambda l: l.state != 'ongoing'):
            raise UserError(self.env._("Seul un emprunt en cours peut être restitué."))
        self.write({'state': 'returned', 'date_return': fields.Date.context_today(self)})
        self.resource_id._library_process_reservation_queue()

    def action_cancel(self):
        if self.filtered(lambda l: l.state not in ('draft', 'ongoing')):
            raise UserError(self.env._("Cet emprunt est déjà clos."))
        resources = self.filtered(lambda l: l.state == 'ongoing').resource_id
        self.state = 'cancelled'
        resources._library_process_reservation_queue()

    @api.model
    def _cron_expire_loans(self):
        """Tâche planifiée quotidienne : expiration des emprunts échus."""
        today = fields.Date.context_today(self)
        loans = self.search([('state', '=', 'ongoing'), ('date_due', '<', today)])
        loans.state = 'expired'
        for loan in loans:
            loan.message_post(body=self.env._("Emprunt expiré automatiquement : l'accès a été révoqué."))
        loans.resource_id._library_process_reservation_queue()
        return loans
```

### `esmt_library/models/esmt_library_member.py`

```python
from odoo import api, fields, models


class EsmtLibraryMember(models.Model):
    """Usager de la bibliothèque (étudiant, enseignant, chercheur...).

    L'usager est relié, quand il en possède un, à son compte utilisateur
    Odoo (res.users) : c'est ce lien qui permet aux règles d'accès de
    restreindre un lecteur à ses propres emprunts et réservations.
    """
    _name = 'esmt.library.member'
    _description = "Usager"
    _inherit = ['mail.thread']
    _order = 'name, id'

    name = fields.Char(string="Nom complet", required=True, tracking=True)
    card_number = fields.Char(
        string="N° de carte", required=True, copy=False, readonly=True,
        default=lambda self: self.env._("Nouveau"),
    )
    registration_number = fields.Char(string="Matricule", tracking=True)
    category_id = fields.Many2one(
        'esmt.library.member.category', string="Catégorie d'usager",
        required=True, ondelete='restrict', tracking=True,
    )
    user_id = fields.Many2one('res.users', string="Utilisateur Odoo", ondelete='set null', tracking=True)
    email = fields.Char(string="Courriel")
    phone = fields.Char(string="Téléphone")
    program = fields.Char(string="Filière / département")
    date_expiry = fields.Date(string="Fin de validité de la carte", tracking=True)
    is_card_valid = fields.Boolean(string="Carte valide", compute='_compute_is_card_valid')
    loan_ids = fields.One2many('esmt.library.loan', 'member_id', string="Emprunts")
    reservation_ids = fields.One2many('esmt.library.reservation', 'member_id', string="Réservations")
    active_loan_count = fields.Integer(string="Emprunts en cours", compute='_compute_counts')
    active_reservation_count = fields.Integer(string="Réservations actives", compute='_compute_counts')
    active = fields.Boolean(default=True)

    _card_number_uniq = models.Constraint("UNIQUE (card_number)", "Ce numéro de carte existe déjà.")
    _user_uniq = models.UniqueIndex("(user_id) WHERE user_id IS NOT NULL", "Cet utilisateur est déjà lié à un usager.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('card_number', self.env._("Nouveau")) == self.env._("Nouveau"):
                vals['card_number'] = self.env['ir.sequence'].next_by_code('esmt.library.member')
        return super().create(vals_list)

    @api.depends('date_expiry')
    def _compute_is_card_valid(self):
        today = fields.Date.context_today(self)
        for member in self:
            member.is_card_valid = member.active and (not member.date_expiry or member.date_expiry >= today)

    @api.depends('loan_ids.state', 'reservation_ids.state')
    def _compute_counts(self):
        for member in self:
            member.active_loan_count = len(member.loan_ids.filtered(lambda l: l.state == 'ongoing'))
            member.active_reservation_count = len(
                member.reservation_ids.filtered(lambda r: r.state in ('waiting', 'available'))
            )

    @api.model
    def _get_current_member(self):
        """Usager lié à l'utilisateur connecté (recordset vide sinon).

        sudo() est justifié : l'appelant doit pouvoir identifier l'usager
        avant tout contrôle d'accès ; on ne renvoie qu'un seul enregistrement
        filtré sur l'utilisateur courant.
        """
        return self.sudo().search([('user_id', '=', self.env.uid)], limit=1).sudo(False)
```

### `esmt_library/models/esmt_library_member_category.py`

```python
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
```

### `esmt_library/models/esmt_library_reservation.py`

```python
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

RESERVATION_STATES = [
    ('waiting', "En attente"),
    ('available', "Disponible"),
    ('done', "Transformée en emprunt"),
    ('expired', "Expirée"),
    ('cancelled', "Annulée"),
]


class EsmtLibraryReservation(models.Model):
    """Réservation d'une ressource à accès restreint dont toutes les
    licences sont en cours d'emprunt.

    Cycle de vie : En attente -> Disponible (une licence se libère, elle
    est bloquée pour l'usager pendant un délai) -> Transformée en emprunt,
    ou Expirée si l'usager ne la retire pas à temps.
    """
    _name = 'esmt.library.reservation'
    _description = "Réservation"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_request desc, id desc'

    member_id = fields.Many2one(
        'esmt.library.member', string="Usager", required=True, index=True, ondelete='cascade', tracking=True,
    )
    resource_id = fields.Many2one(
        'esmt.library.resource', string="Ressource", required=True, index=True, ondelete='cascade', tracking=True,
        domain=[('access_level', '=', 'restricted'), ('state', '=', 'published')],
    )
    date_request = fields.Datetime(string="Date de demande", required=True, default=fields.Datetime.now, readonly=True)
    date_available = fields.Date(string="Disponible depuis", readonly=True, copy=False)
    date_expiry = fields.Date(string="À retirer avant le", readonly=True, copy=False)
    state = fields.Selection(RESERVATION_STATES, string="État", default='waiting', required=True, tracking=True, copy=False)
    loan_id = fields.Many2one('esmt.library.loan', string="Emprunt généré", readonly=True, copy=False)
    queue_position = fields.Integer(string="Rang dans la file", compute='_compute_queue_position')

    @api.depends('state', 'date_request', 'resource_id')
    def _compute_queue_position(self):
        for reservation in self:
            if reservation.state != 'waiting' or not reservation.id:
                reservation.queue_position = 0
                continue
            reservation.queue_position = self.sudo().search_count([
                ('resource_id', '=', reservation.resource_id.id),
                ('state', '=', 'waiting'),
                '|', ('date_request', '<', reservation.date_request),
                '&', ('date_request', '=', reservation.date_request), ('id', '<=', reservation.id),
            ])

    @api.model_create_multi
    def create(self, vals_list):
        reservations = super().create(vals_list)
        reservations._check_creation_rules()
        return reservations

    def _check_creation_rules(self):
        """Règles RG-R1 à RG-R4, vérifiées à la création seulement."""
        Reservation = self.sudo()
        for reservation in self:
            resource, member = reservation.resource_id, reservation.member_id
            if resource.access_level != 'restricted':
                raise ValidationError(self.env._("Seules les ressources à accès restreint se réservent."))
            if resource.sudo().available_license_count > 0 and not resource.sudo().reservation_ids.filtered(
                lambda r: r.state in ('waiting', 'available') and r != reservation
            ):
                raise ValidationError(self.env._(
                    "Une licence de « %s » est disponible : empruntez directement la ressource.", resource.name,
                ))
            if Reservation.search_count([
                ('member_id', '=', member.id), ('resource_id', '=', resource.id),
                ('state', 'in', ('waiting', 'available')), ('id', '!=', reservation.id),
            ]):
                raise ValidationError(self.env._("%s a déjà une réservation active pour cette ressource.", member.name))
            if self.env['esmt.library.loan'].sudo().search_count([
                ('member_id', '=', member.id), ('resource_id', '=', resource.id), ('state', '=', 'ongoing'),
            ]):
                raise ValidationError(self.env._("%s a déjà cette ressource en emprunt.", member.name))
            active = Reservation.search_count([
                ('member_id', '=', member.id), ('state', 'in', ('waiting', 'available')),
            ])
            if active > member.category_id.max_reservations:
                raise ValidationError(self.env._(
                    "Quota atteint : %(cat)s limite les réservations simultanées à %(max)s.",
                    cat=member.category_id.name, max=member.category_id.max_reservations,
                ))

    def _library_make_available(self):
        hold_days = self.env['ir.config_parameter'].sudo().get_int('esmt_library.reservation_hold_days', 3)
        today = fields.Date.context_today(self)
        self.write({
            'state': 'available',
            'date_available': today,
            'date_expiry': today + timedelta(days=hold_days),
        })
        for reservation in self:
            reservation.message_post(body=self.env._(
                "La ressource « %(res)s » est disponible pour vous jusqu'au %(date)s.",
                res=reservation.resource_id.name, date=reservation.date_expiry,
            ))

    def action_convert_to_loan(self):
        self.ensure_one()
        self.check_access('read')  # le lecteur ne peut agir que sur ses réservations
        if self.state != 'available':
            raise UserError(self.env._("Seule une réservation disponible peut être transformée en emprunt."))
        # L'emprunt est créé en sudo : un lecteur ne crée pas d'emprunt
        # directement, mais sa réservation disponible lui en ouvre le droit.
        loan = self.env['esmt.library.loan'].sudo().create({
            'member_id': self.member_id.id,
            'resource_id': self.resource_id.id,
        })
        self.sudo().write({'state': 'done', 'loan_id': loan.id})
        loan.action_confirm()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'esmt.library.loan',
            'res_id': loan.id,
            'view_mode': 'form',
        }

    def action_cancel(self):
        # Le lecteur n'a pas le droit d'écriture sur les réservations : on
        # vérifie qu'il peut lire celles-ci (donc qu'elles sont à lui), puis
        # on écrit en sudo un état fixe et contrôlé.
        self.check_access('read')
        if self.filtered(lambda r: r.state not in ('waiting', 'available')):
            raise UserError(self.env._("Cette réservation est déjà close."))
        released = self.filtered(lambda r: r.state == 'available').resource_id
        self.sudo().state = 'cancelled'
        released._library_process_reservation_queue()

    @api.model
    def _cron_expire_reservations(self):
        today = fields.Date.context_today(self)
        reservations = self.search([('state', '=', 'available'), ('date_expiry', '<', today)])
        reservations.state = 'expired'
        reservations.resource_id._library_process_reservation_queue()
        return reservations
```

### `esmt_library/models/esmt_library_resource.py`

```python
from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError

RESOURCE_TYPES = [
    ('book', "Livre"),
    ('thesis_master', "Mémoire"),
    ('thesis_phd', "Thèse"),
    ('report', "Rapport"),
    ('journal', "Revue"),
    ('article', "Article scientifique"),
    ('course', "Support pédagogique"),
]

ACCESS_LEVELS = [
    ('open', "Libre accès"),
    ('consult', "Consultation seule"),
    ('restricted', "Accès restreint (emprunt)"),
    ('confidential', "Confidentiel"),
]

LANGUAGES = [
    ('fr', "Français"),
    ('en', "Anglais"),
    ('ar', "Arabe"),
    ('wo', "Wolof"),
    ('other', "Autre"),
]


class EsmtLibraryResource(models.Model):
    """Ressource documentaire : entité centrale de la bibliothèque.

    Le niveau d'accès (access_level) pilote toute la politique :
      - open         : consultation et téléchargement (si la catégorie
                       d'usager l'autorise) ;
      - consult      : consultation en ligne uniquement ;
      - restricted   : consultation réservée aux usagers ayant un emprunt
                       en cours ; le nombre de licences limite les
                       emprunts simultanés ;
      - confidential : réservé au personnel de la bibliothèque.
    """
    _name = 'esmt.library.resource'
    _description = "Ressource documentaire"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'publication_year desc, name, id'

    # --- Identification -------------------------------------------------
    name = fields.Char(string="Titre", required=True, tracking=True, index='trigram')
    subtitle = fields.Char(string="Sous-titre")
    code = fields.Char(
        string="Cote", required=True, copy=False, readonly=True,
        default=lambda self: self.env._("Nouveau"),
    )
    resource_type = fields.Selection(RESOURCE_TYPES, string="Type", required=True, default='book', tracking=True)
    image_1920 = fields.Image(string="Couverture", max_width=1920, max_height=1920)
    image_128 = fields.Image(string="Vignette", related='image_1920', max_width=128, max_height=128, store=True)

    # --- Description bibliographique -------------------------------------
    contribution_ids = fields.One2many('esmt.library.contribution', 'resource_id', string="Auteurs et contributeurs", copy=True)
    author_names = fields.Char(string="Auteurs", compute='_compute_author_names', store=True)
    publisher_id = fields.Many2one(
        'res.partner', string="Éditeur", domain=[('is_library_publisher', '=', True)],
        ondelete='restrict', index='btree_not_null',
    )
    publication_year = fields.Integer(string="Année de publication")
    isbn = fields.Char(string="ISBN")
    issn = fields.Char(string="ISSN")
    doi = fields.Char(string="DOI")
    language = fields.Selection(LANGUAGES, string="Langue", default='fr')
    page_count = fields.Integer(string="Nombre de pages")
    abstract = fields.Html(string="Résumé")
    institution = fields.Char(string="Établissement de soutenance", help="Pour les mémoires et thèses.")
    defense_date = fields.Date(string="Date de soutenance")

    # --- Classement --------------------------------------------------------
    category_id = fields.Many2one(
        'esmt.library.category', string="Catégorie", required=True, ondelete='restrict', tracking=True, index=True,
    )
    discipline_ids = fields.Many2many(
        'esmt.library.discipline', 'esmt_library_resource_discipline_rel',
        'resource_id', 'discipline_id', string="Disciplines",
    )
    tag_ids = fields.Many2many('esmt.library.tag', string="Mots-clés")

    # --- Accès et diffusion ------------------------------------------------
    state = fields.Selection(
        [('draft', "Brouillon"), ('published', "Publiée")],
        string="État", default='draft', required=True, tracking=True, copy=False,
    )
    access_level = fields.Selection(ACCESS_LEVELS, string="Niveau d'accès", required=True, default='open', tracking=True)
    allowed_member_category_ids = fields.Many2many(
        'esmt.library.member.category', string="Catégories d'usagers autorisées",
        help="Laisser vide pour ouvrir la ressource à toutes les catégories d'usagers.",
    )
    license_count = fields.Integer(
        string="Licences simultanées", default=1,
        help="Nombre d'emprunts simultanés autorisés pour une ressource à accès restreint.",
    )
    file_ids = fields.One2many('esmt.library.file', 'resource_id', string="Fichiers numériques")
    file_count = fields.Integer(string="Fichiers", compute='_compute_file_count')

    # --- Circulation et statistiques --------------------------------------
    loan_ids = fields.One2many('esmt.library.loan', 'resource_id', string="Emprunts")
    reservation_ids = fields.One2many('esmt.library.reservation', 'resource_id', string="Réservations")
    access_log_ids = fields.One2many('esmt.library.access.log', 'resource_id', string="Journal des accès")
    active_loan_count = fields.Integer(string="Emprunts en cours", compute='_compute_circulation')
    available_license_count = fields.Integer(string="Licences disponibles", compute='_compute_circulation')
    waiting_reservation_count = fields.Integer(string="Réservations en attente", compute='_compute_circulation')
    view_count = fields.Integer(string="Consultations", compute='_compute_access_stats')
    download_count = fields.Integer(string="Téléchargements", compute='_compute_access_stats')
    active = fields.Boolean(default=True)

    # --- Contraintes déclarées comme attributs (Odoo 19+) -----------------
    _license_count_positive = models.Constraint(
        "CHECK (license_count >= 0)", "Le nombre de licences ne peut pas être négatif.",
    )
    _code_uniq = models.Constraint("UNIQUE (code)", "Cette cote est déjà utilisée.")
    _isbn_uniq = models.UniqueIndex("(isbn) WHERE isbn IS NOT NULL", "Cet ISBN est déjà catalogué.")

    # ------------------------------------------------------------------ CRUD
    @api.model_create_multi
    def create(self, vals_list):
        sequence = self.env['ir.sequence']
        for vals in vals_list:
            if vals.get('code', self.env._("Nouveau")) == self.env._("Nouveau"):
                vals['code'] = sequence.next_by_code('esmt.library.resource')
        return super().create(vals_list)

    # -------------------------------------------------------------- Computes
    @api.depends('contribution_ids.author_id.name', 'contribution_ids.role', 'contribution_ids.sequence')
    def _compute_author_names(self):
        for resource in self:
            authors = resource.contribution_ids.filtered(lambda c: c.role in ('author', 'co_author'))
            resource.author_names = ", ".join(authors.sorted('sequence').author_id.mapped('name'))

    @api.depends('file_ids')
    def _compute_file_count(self):
        for resource in self:
            resource.file_count = len(resource.file_ids)

    @api.depends('loan_ids.state', 'reservation_ids.state', 'license_count')
    def _compute_circulation(self):
        # sudo() indispensable : un lecteur ne voit que SES emprunts (règle
        # ir.access) ; sans sudo, il croirait toutes les licences libres.
        loan_groups = self.env['esmt.library.loan'].sudo()._read_group(
            [('resource_id', 'in', self.ids), ('state', '=', 'ongoing')], ['resource_id'], ['__count'],
        )
        loans = {resource.id: count for resource, count in loan_groups}
        resa_groups = self.env['esmt.library.reservation'].sudo()._read_group(
            [('resource_id', 'in', self.ids), ('state', '=', 'waiting')], ['resource_id'], ['__count'],
        )
        reservations = {resource.id: count for resource, count in resa_groups}
        for resource in self:
            resource.active_loan_count = loans.get(resource.id, 0)
            resource.available_license_count = max(resource.license_count - resource.active_loan_count, 0)
            resource.waiting_reservation_count = reservations.get(resource.id, 0)

    def _compute_access_stats(self):
        # Les statistiques sont lues en sudo : un lecteur voit les compteurs
        # sans avoir accès au journal détaillé (données personnelles).
        groups = self.env['esmt.library.access.log'].sudo()._read_group(
            [('resource_id', 'in', self.ids)], ['resource_id', 'access_type'], ['__count'],
        )
        stats = {(resource.id, access_type): count for resource, access_type, count in groups}
        for resource in self:
            resource.view_count = stats.get((resource.id, 'view'), 0)
            resource.download_count = stats.get((resource.id, 'download'), 0)

    # ----------------------------------------------------------- Contraintes
    @api.constrains('publication_year')
    def _check_publication_year(self):
        current_year = fields.Date.context_today(self).year
        for resource in self:
            if resource.publication_year and not 1450 <= resource.publication_year <= current_year + 1:
                raise ValidationError(self.env._(
                    "L'année de publication %(year)s n'est pas plausible.", year=resource.publication_year,
                ))

    @api.constrains('access_level', 'license_count')
    def _check_restricted_licenses(self):
        for resource in self:
            if resource.access_level == 'restricted' and resource.license_count < 1:
                raise ValidationError(self.env._(
                    "Une ressource à accès restreint doit disposer d'au moins une licence.",
                ))

    # --------------------------------------------------------------- Actions
    def action_publish(self):
        for resource in self:
            if not resource.file_ids:
                raise UserError(self.env._(
                    "Impossible de publier « %s » : aucun fichier numérique n'est attaché.", resource.name,
                ))
        self.state = 'published'

    def action_set_draft(self):
        self.state = 'draft'

    def action_borrow(self):
        """Emprunt en libre-service par le lecteur connecté.

        Le lecteur n'a qu'un droit de lecture sur les emprunts : l'emprunt
        est donc créé en sudo, mais seulement pour sa propre carte et sur
        une ressource qu'il a le droit de lire. Les contraintes du modèle
        (licences, quota, validité de la carte) s'appliquent quand même.
        """
        self.ensure_one()
        self.check_access('read')
        member = self.env['esmt.library.member']._get_current_member()
        if not member:
            raise UserError(self.env._("Votre compte n'est lié à aucune carte d'usager."))
        loan = self.env['esmt.library.loan'].sudo().create({'member_id': member.id, 'resource_id': self.id})
        loan.action_confirm()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'esmt.library.loan',
            'res_id': loan.id,
            'view_mode': 'form',
        }

    def action_reserve(self):
        self.ensure_one()
        self.check_access('read')
        member = self.env['esmt.library.member']._get_current_member()
        if not member:
            raise UserError(self.env._("Votre compte n'est lié à aucune carte d'usager."))
        reservation = self.env['esmt.library.reservation'].create({'member_id': member.id, 'resource_id': self.id})
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'esmt.library.reservation',
            'res_id': reservation.id,
            'view_mode': 'form',
        }

    def action_view_loans(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.env._("Emprunts"),
            'res_model': 'esmt.library.loan',
            'view_mode': 'list,form',
            'domain': [('resource_id', '=', self.id)],
            'context': {'default_resource_id': self.id},
        }

    def action_view_access_logs(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.env._("Journal des accès"),
            'res_model': 'esmt.library.access.log',
            'view_mode': 'list,pivot,graph',
            'domain': [('resource_id', '=', self.id)],
        }

    # ------------------------------------------------- File d'attente
    def _library_process_reservation_queue(self):
        """Met à disposition la plus ancienne réservation en attente
        pour chaque licence libérée."""
        Reservation = self.env['esmt.library.reservation'].sudo()
        for resource in self:
            free = resource.license_count - resource.sudo().active_loan_count
            free -= Reservation.search_count([('resource_id', '=', resource.id), ('state', '=', 'available')])
            if free <= 0:
                continue
            waiting = Reservation.search(
                [('resource_id', '=', resource.id), ('state', '=', 'waiting')],
                order='date_request, id', limit=free,
            )
            waiting._library_make_available()

    # ------------------------------------------------- Politique d'accès
    def _library_check_access(self, mode):
        """Vérifie que l'utilisateur courant peut consulter ou télécharger.

        :param mode: 'view' ou 'download'
        :return: l'usager concerné (vide pour le personnel)
        :raise AccessError: avec un message expliquant le refus
        """
        self.ensure_one()
        if self.env.user.has_group('esmt_library.group_library_librarian'):
            return self.env['esmt.library.member']
        member = self.env['esmt.library.member']._get_current_member()
        if not member:
            raise AccessError(self.env._("Votre compte n'est lié à aucune carte d'usager."))
        if not member.is_card_valid:
            raise AccessError(self.env._("Votre carte d'usager n'est plus valide."))
        if self.state != 'published' or self.access_level == 'confidential':
            raise AccessError(self.env._("Cette ressource n'est pas accessible."))
        if self.allowed_member_category_ids and member.category_id not in self.allowed_member_category_ids:
            raise AccessError(self.env._(
                "Cette ressource est réservée aux catégories : %s.",
                ", ".join(self.allowed_member_category_ids.mapped('name')),
            ))
        if self.access_level == 'restricted':
            has_loan = self.env['esmt.library.loan'].sudo().search_count([
                ('member_id', '=', member.id), ('resource_id', '=', self.id), ('state', '=', 'ongoing'),
            ], limit=1)
            if not has_loan:
                raise AccessError(self.env._("Cette ressource nécessite un emprunt en cours."))
        if mode == 'download':
            if self.access_level != 'open':
                raise AccessError(self.env._("Cette ressource est en consultation seule."))
            if not member.category_id.can_download:
                raise AccessError(self.env._("Votre catégorie d'usager n'autorise pas le téléchargement."))
        return member
```

### `esmt_library/models/esmt_library_tag.py`

```python
from odoo import fields, models


class EsmtLibraryTag(models.Model):
    """Mot-clé libre servant à l'indexation et à la recherche."""
    _name = 'esmt.library.tag'
    _description = "Mot-clé"
    _order = 'name, id'

    name = fields.Char(string="Mot-clé", required=True)
    color = fields.Integer(string="Couleur")

    _name_uniq = models.Constraint("UNIQUE (name)", "Ce mot-clé existe déjà.")
```

### `esmt_library/models/res_partner.py`

```python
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
```

### `esmt_library/controllers/__init__.py`

```python
from . import library_file
```

### `esmt_library/controllers/library_file.py`

```python
from odoo import http
from odoo.exceptions import AccessError
from odoo.http import request


class LibraryFileController(http.Controller):
    """Point de passage unique vers le contenu des fichiers numériques.

    1. le fichier est cherché avec les droits de l'utilisateur (ir.access) ;
    2. la politique documentaire est appliquée (_library_check_access) ;
    3. l'accès est journalisé ;
    4. le contenu est servi, en sudo puisque le champ binaire est réservé
       aux bibliothécaires.
    """

    @http.route(
        '/esmt_library/file/<int:file_id>/<any(view,download):mode>',
        type='http', auth='user', methods=['GET'],
    )
    def library_file(self, file_id, mode):
        file = request.env['esmt.library.file'].search([('id', '=', file_id)], limit=1)
        if not file:
            raise request.not_found()
        try:
            member = file._library_check_access(mode)
        except AccessError as error:
            return request.make_response(
                str(error), headers=[('Content-Type', 'text/plain; charset=utf-8')], status=403,
            )
        file._library_log_access(mode, member, ip_address=request.httprequest.remote_addr)
        stream = request.env['ir.binary']._get_stream_from(file.sudo(), 'datas', filename_field='file_name')
        return stream.get_response(as_attachment=(mode == 'download'))
```

### `esmt_library/wizard/__init__.py`

```python
from . import esmt_library_loan_extend
```

### `esmt_library/wizard/esmt_library_loan_extend.py`

```python
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError


class EsmtLibraryLoanExtend(models.TransientModel):
    """Assistant de prolongation groupée des emprunts.

    Un TransientModel est stocké temporairement puis purgé
    automatiquement : il sert d'écran de saisie pour une opération
    ponctuelle (ici, prolonger N emprunts de X jours).
    """
    _name = 'esmt.library.loan.extend'
    _description = "Assistant de prolongation d'emprunts"

    loan_ids = fields.Many2many('esmt.library.loan', string="Emprunts", required=True)
    days = fields.Integer(string="Prolonger de (jours)", required=True, default=7)
    reason = fields.Char(string="Motif")

    @api.model
    def default_get(self, fields_list):
        values = super().default_get(fields_list)
        if 'loan_ids' in fields_list and self.env.context.get('active_model') == 'esmt.library.loan':
            values['loan_ids'] = [fields.Command.set(self.env.context.get('active_ids', []))]
        return values

    def action_apply(self):
        self.ensure_one()
        if self.days <= 0:
            raise UserError(self.env._("La prolongation doit être d'au moins un jour."))
        max_extensions = self.env['ir.config_parameter'].sudo().get_int('esmt_library.max_extensions', 2)
        for loan in self.loan_ids:
            if loan.state != 'ongoing':
                raise UserError(self.env._("L'emprunt %s n'est pas en cours.", loan.name))
            if loan.resource_id.waiting_reservation_count:
                raise UserError(self.env._(
                    "L'emprunt %s ne peut pas être prolongé : la ressource est réservée par d'autres usagers.",
                    loan.name,
                ))
            if loan.extension_count >= max_extensions:
                raise UserError(self.env._(
                    "L'emprunt %(loan)s a atteint le nombre maximal de prolongations (%(max)s).",
                    loan=loan.name, max=max_extensions,
                ))
        for loan in self.loan_ids:
            loan.write({
                'date_due': loan.date_due + timedelta(days=self.days),
                'extension_count': loan.extension_count + 1,
            })
            loan.message_post(body=self.env._(
                "Emprunt prolongé de %(days)s jours. Motif : %(reason)s",
                days=self.days, reason=self.reason or "-",
            ))
        return {'type': 'ir.actions.act_window_close'}
```

### `esmt_library/wizard/esmt_library_loan_extend_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_loan_extend_view_form" model="ir.ui.view">
        <field name="name">esmt.library.loan.extend.form</field>
        <field name="model">esmt.library.loan.extend</field>
        <field name="arch" type="xml">
            <form string="Prolonger des emprunts">
                <group>
                    <field name="loan_ids" widget="many2many_tags"/>
                    <field name="days"/>
                    <field name="reason"/>
                </group>
                <footer>
                    <button name="action_apply" type="object" string="Prolonger" class="btn-primary" data-hotkey="q"/>
                    <button string="Annuler" special="cancel" class="btn-secondary" data-hotkey="x"/>
                </footer>
            </form>
        </field>
    </record>

    <!-- binding_model_id : l'action apparaît dans le menu "Actions" de la liste des emprunts -->
    <record id="esmt_library_loan_extend_action" model="ir.actions.act_window">
        <field name="name">Prolonger les emprunts</field>
        <field name="res_model">esmt.library.loan.extend</field>
        <field name="view_mode">form</field>
        <field name="target">new</field>
        <field name="binding_model_id" ref="model_esmt_library_loan"/>
        <field name="binding_view_types">list,form</field>
        <field name="group_ids" eval="[(4, ref('group_library_librarian'))]"/>
    </record>
</odoo>
```

### `esmt_library/report/__init__.py`

```python
from . import esmt_library_activity_report
```

### `esmt_library/report/esmt_library_activity_report.py`

```python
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
```

### `esmt_library/report/esmt_library_activity_report_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_activity_report_view_graph" model="ir.ui.view">
        <field name="name">esmt.library.activity.report.graph</field>
        <field name="model">esmt.library.activity.report</field>
        <field name="arch" type="xml">
            <graph string="Activité de la bibliothèque" type="bar" stacked="1" sample="1">
                <field name="date" interval="month"/>
                <field name="activity_type"/>
                <field name="nbr" type="measure"/>
            </graph>
        </field>
    </record>

    <record id="esmt_library_activity_report_view_pivot" model="ir.ui.view">
        <field name="name">esmt.library.activity.report.pivot</field>
        <field name="model">esmt.library.activity.report</field>
        <field name="arch" type="xml">
            <pivot string="Activité de la bibliothèque" sample="1">
                <field name="category_id" type="row"/>
                <field name="activity_type" type="col"/>
                <field name="nbr" type="measure"/>
            </pivot>
        </field>
    </record>

    <record id="esmt_library_activity_report_view_search" model="ir.ui.view">
        <field name="name">esmt.library.activity.report.search</field>
        <field name="model">esmt.library.activity.report</field>
        <field name="arch" type="xml">
            <search>
                <field name="resource_id"/>
                <field name="category_id"/>
                <field name="member_category_id"/>
                <filter string="Consultations" name="views" domain="[('activity_type', '=', 'view')]"/>
                <filter string="Téléchargements" name="downloads" domain="[('activity_type', '=', 'download')]"/>
                <filter string="Emprunts" name="loans" domain="[('activity_type', '=', 'loan')]"/>
                <separator/>
                <filter string="Date" name="filter_date" date="date" default_period="year"/>
                <group>
                    <filter string="Type de ressource" name="group_type" context="{'group_by': 'resource_type'}"/>
                    <filter string="Catégorie documentaire" name="group_category" context="{'group_by': 'category_id'}"/>
                    <filter string="Catégorie d'usager" name="group_member_category" context="{'group_by': 'member_category_id'}"/>
                    <filter string="Ressource" name="group_resource" context="{'group_by': 'resource_id'}"/>
                </group>
            </search>
        </field>
    </record>

    <record id="esmt_library_activity_report_action" model="ir.actions.act_window">
        <field name="name">Tableau de bord</field>
        <field name="res_model">esmt.library.activity.report</field>
        <field name="view_mode">graph,pivot</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_empty_folder">Aucune activité enregistrée</p>
            <p>Les consultations, téléchargements et emprunts alimentent automatiquement ce tableau de bord.</p>
        </field>
    </record>
</odoo>
```

### `esmt_library/report/esmt_library_loan_reports.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_loan_report_receipt" model="ir.actions.report">
        <field name="name">Bordereau d'emprunt</field>
        <field name="model">esmt.library.loan</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">esmt_library.report_loan_receipt</field>
        <field name="print_report_name">'Bordereau - %s' % object.name</field>
        <field name="binding_model_id" ref="model_esmt_library_loan"/>
        <field name="binding_type">report</field>
    </record>
</odoo>
```

### `esmt_library/report/esmt_library_loan_templates.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <template id="report_loan_receipt_document">
        <t t-call="web.external_layout">
            <div class="page">
                <h2>Bordereau d'emprunt <span t-field="loan.name"/></h2>
                <p>Bibliothèque numérique de l'ESMT</p>
                <table class="table table-sm o_esmt_library_receipt">
                    <tbody>
                        <tr><th>Usager</th><td><span t-field="loan.member_id.name"/> (<span t-field="loan.member_id.card_number"/>)</td></tr>
                        <tr><th>Catégorie</th><td><span t-field="loan.member_id.category_id.name"/></td></tr>
                        <tr><th>Ressource</th><td><span t-field="loan.resource_id.name"/></td></tr>
                        <tr><th>Cote</th><td><span t-field="loan.resource_id.code"/></td></tr>
                        <tr><th>Auteurs</th><td><span t-field="loan.resource_id.author_names"/></td></tr>
                        <tr><th>Début</th><td><span t-field="loan.date_start"/></td></tr>
                        <tr><th>Échéance</th><td><span t-field="loan.date_due"/></td></tr>
                        <tr><th>État</th><td><span t-field="loan.state"/></td></tr>
                    </tbody>
                </table>
                <p>L'accès à la ressource est automatiquement révoqué à l'échéance.
                   La reproduction et la diffusion du document sont interdites.</p>
            </div>
        </t>
    </template>

    <template id="report_loan_receipt">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="loan">
                <t t-call="esmt_library.report_loan_receipt_document"/>
            </t>
        </t>
    </template>
</odoo>
```

### `esmt_library/security/esmt_library_security.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Catégorie d'application : regroupe les droits dans la fiche utilisateur -->
    <record id="module_category_esmt_library" model="ir.module.category">
        <field name="name">Bibliothèque numérique</field>
        <field name="sequence">20</field>
    </record>

    <!-- Odoo 19+ : un "privilège" regroupe les groupes d'une même application.
         La fiche utilisateur affiche alors une liste déroulante unique
         Lecteur / Bibliothécaire / Administrateur. -->
    <record id="res_groups_privilege_esmt_library" model="res.groups.privilege">
        <field name="name">Bibliothèque numérique</field>
        <field name="category_id" ref="module_category_esmt_library"/>
    </record>

    <record id="group_library_reader" model="res.groups">
        <field name="name">Lecteur</field>
        <field name="sequence">10</field>
        <field name="privilege_id" ref="res_groups_privilege_esmt_library"/>
        <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
        <field name="comment">Consulte le catalogue, emprunte et réserve pour son propre compte.</field>
    </record>

    <record id="group_library_librarian" model="res.groups">
        <field name="name">Bibliothécaire</field>
        <field name="sequence">20</field>
        <field name="privilege_id" ref="res_groups_privilege_esmt_library"/>
        <field name="implied_ids" eval="[(4, ref('group_library_reader'))]"/>
        <field name="comment">Gère le catalogue, les fichiers, les usagers, les emprunts et les réservations.</field>
    </record>

    <record id="group_library_manager" model="res.groups">
        <field name="name">Administrateur</field>
        <field name="sequence">30</field>
        <field name="privilege_id" ref="res_groups_privilege_esmt_library"/>
        <field name="implied_ids" eval="[(4, ref('group_library_librarian'))]"/>
        <field name="user_ids" eval="[(4, ref('base.user_root')), (4, ref('base.user_admin'))]"/>
        <field name="comment">Configure la politique documentaire et consulte les journaux d'audit.</field>
    </record>
</odoo>
```

### `esmt_library/security/ir.access.csv`

```csv
id,name,model_id,group_id/id,operation,domain
access_category_reader,category reader,esmt.library.category,group_library_reader,r,
access_category_librarian,category librarian,esmt.library.category,group_library_librarian,crud,
access_discipline_reader,discipline reader,esmt.library.discipline,group_library_reader,r,
access_discipline_librarian,discipline librarian,esmt.library.discipline,group_library_librarian,crud,
access_tag_reader,tag reader,esmt.library.tag,group_library_reader,r,
access_tag_librarian,tag librarian,esmt.library.tag,group_library_librarian,crud,
access_author_reader,author reader,esmt.library.author,group_library_reader,r,
access_author_librarian,author librarian,esmt.library.author,group_library_librarian,crud,
access_contribution_reader,contribution reader,esmt.library.contribution,group_library_reader,r,
access_contribution_librarian,contribution librarian,esmt.library.contribution,group_library_librarian,crud,
access_member_category_reader,member category reader,esmt.library.member.category,group_library_reader,r,
access_member_category_manager,member category manager,esmt.library.member.category,group_library_manager,crud,
access_member_reader_own,member reader: own card,esmt.library.member,group_library_reader,r,"[('user_id', '=', user.id)]"
access_member_librarian,member librarian,esmt.library.member,group_library_librarian,crud,
access_resource_reader,resource reader: published and allowed,esmt.library.resource,group_library_reader,r,"[('state', '=', 'published'), ('access_level', '!=', 'confidential'), '|', ('allowed_member_category_ids', '=', False), ('allowed_member_category_ids.member_ids.user_id', '=', user.id)]"
access_resource_librarian,resource librarian,esmt.library.resource,group_library_librarian,crud,
access_file_reader,file reader: files of published resources,esmt.library.file,group_library_reader,r,"[('resource_id.state', '=', 'published'), ('resource_id.access_level', '!=', 'confidential')]"
access_file_librarian,file librarian,esmt.library.file,group_library_librarian,crud,
access_loan_reader_own,loan reader: own loans,esmt.library.loan,group_library_reader,r,"[('member_id.user_id', '=', user.id)]"
access_loan_librarian,loan librarian,esmt.library.loan,group_library_librarian,crud,
access_reservation_reader_own,reservation reader: own reservations,esmt.library.reservation,group_library_reader,cr,"[('member_id.user_id', '=', user.id)]"
access_reservation_librarian,reservation librarian,esmt.library.reservation,group_library_librarian,crud,
access_access_log_librarian,access log librarian,esmt.library.access.log,group_library_librarian,r,
access_access_log_manager,access log manager,esmt.library.access.log,group_library_manager,rd,
access_activity_report_librarian,activity report librarian,esmt.library.activity.report,group_library_librarian,r,
access_loan_extend_librarian,loan extend wizard librarian,esmt.library.loan.extend,group_library_librarian,crud,
access_partner_librarian,publisher management by librarians,res.partner,group_library_librarian,cru,"[('is_library_publisher', '=', True)]"
```

### `esmt_library/data/esmt_library_data.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<!-- Données initiales : chargées à l'installation, non écrasées lors des mises à jour
     (noupdate="1"), pour préserver les modifications faites par l'établissement. -->
<odoo noupdate="1">

    <!-- Séquences de numérotation -->
    <record id="seq_esmt_library_resource" model="ir.sequence">
        <field name="name">Cote des ressources</field>
        <field name="code">esmt.library.resource</field>
        <field name="prefix">ESMT-%(year)s-</field>
        <field name="padding">5</field>
        <field name="company_id" eval="False"/>
    </record>
    <record id="seq_esmt_library_loan" model="ir.sequence">
        <field name="name">Emprunts</field>
        <field name="code">esmt.library.loan</field>
        <field name="prefix">EMP/%(year)s/</field>
        <field name="padding">5</field>
        <field name="company_id" eval="False"/>
    </record>
    <record id="seq_esmt_library_member" model="ir.sequence">
        <field name="name">Cartes d'usager</field>
        <field name="code">esmt.library.member</field>
        <field name="prefix">CARTE-</field>
        <field name="padding">6</field>
        <field name="company_id" eval="False"/>
    </record>

    <!-- Paramètres de la politique documentaire (Odoo 20 : setters typés) -->
    <function model="ir.config_parameter" name="set_str"
              eval="('esmt_library.allowed_extensions', 'pdf,epub,docx,pptx,xlsx,odt,mp4,mp3,zip')"/>
    <function model="ir.config_parameter" name="set_int" eval="('esmt_library.max_file_size_mb', 50)"/>
    <function model="ir.config_parameter" name="set_int" eval="('esmt_library.reservation_hold_days', 3)"/>
    <function model="ir.config_parameter" name="set_int" eval="('esmt_library.max_extensions', 2)"/>

    <!-- Catégories d'usagers et politique de prêt -->
    <record id="member_category_student" model="esmt.library.member.category">
        <field name="name">Étudiant</field>
        <field name="code">ETU</field>
        <field name="sequence">10</field>
        <field name="max_loans">3</field>
        <field name="loan_duration">14</field>
        <field name="max_reservations">2</field>
    </record>
    <record id="member_category_teacher" model="esmt.library.member.category">
        <field name="name">Enseignant</field>
        <field name="code">ENS</field>
        <field name="sequence">20</field>
        <field name="max_loans">8</field>
        <field name="loan_duration">30</field>
        <field name="max_reservations">5</field>
    </record>
    <record id="member_category_researcher" model="esmt.library.member.category">
        <field name="name">Chercheur</field>
        <field name="code">CHR</field>
        <field name="sequence">30</field>
        <field name="max_loans">10</field>
        <field name="loan_duration">30</field>
        <field name="max_reservations">5</field>
    </record>
    <record id="member_category_staff" model="esmt.library.member.category">
        <field name="name">Personnel administratif</field>
        <field name="code">PER</field>
        <field name="sequence">40</field>
        <field name="max_loans">3</field>
        <field name="loan_duration">14</field>
        <field name="max_reservations">2</field>
    </record>
    <record id="member_category_external" model="esmt.library.member.category">
        <field name="name">Lecteur externe</field>
        <field name="code">EXT</field>
        <field name="sequence">50</field>
        <field name="max_loans">1</field>
        <field name="loan_duration">7</field>
        <field name="max_reservations">1</field>
        <field name="can_download" eval="False"/>
    </record>

    <!-- Disciplines -->
    <record id="discipline_telecom" model="esmt.library.discipline">
        <field name="name">Télécommunications</field>
        <field name="code">TEL</field>
    </record>
    <record id="discipline_computer_science" model="esmt.library.discipline">
        <field name="name">Informatique</field>
        <field name="code">INF</field>
    </record>
    <record id="discipline_networks" model="esmt.library.discipline">
        <field name="name">Réseaux et systèmes</field>
        <field name="code">RES</field>
    </record>
    <record id="discipline_security" model="esmt.library.discipline">
        <field name="name">Cybersécurité</field>
        <field name="code">SEC</field>
    </record>
    <record id="discipline_management" model="esmt.library.discipline">
        <field name="name">Management et gestion</field>
        <field name="code">MGT</field>
    </record>
    <record id="discipline_data" model="esmt.library.discipline">
        <field name="name">Science des données</field>
        <field name="code">DAT</field>
    </record>

    <!-- Arborescence des catégories documentaires -->
    <record id="category_telecom" model="esmt.library.category">
        <field name="name">Télécommunications</field>
        <field name="code">TEL</field>
    </record>
    <record id="category_telecom_mobile" model="esmt.library.category">
        <field name="name">Réseaux mobiles</field>
        <field name="code">TEL-MOB</field>
        <field name="parent_id" ref="category_telecom"/>
    </record>
    <record id="category_telecom_transmission" model="esmt.library.category">
        <field name="name">Transmission et radio</field>
        <field name="code">TEL-TRX</field>
        <field name="parent_id" ref="category_telecom"/>
    </record>
    <record id="category_it" model="esmt.library.category">
        <field name="name">Informatique</field>
        <field name="code">INF</field>
    </record>
    <record id="category_it_dev" model="esmt.library.category">
        <field name="name">Génie logiciel</field>
        <field name="code">INF-DEV</field>
        <field name="parent_id" ref="category_it"/>
    </record>
    <record id="category_it_security" model="esmt.library.category">
        <field name="name">Sécurité des systèmes d'information</field>
        <field name="code">INF-SEC</field>
        <field name="parent_id" ref="category_it"/>
    </record>
    <record id="category_it_erp" model="esmt.library.category">
        <field name="name">Systèmes d'information et ERP</field>
        <field name="code">INF-ERP</field>
        <field name="parent_id" ref="category_it"/>
    </record>
    <record id="category_management" model="esmt.library.category">
        <field name="name">Management</field>
        <field name="code">MGT</field>
    </record>
</odoo>
```

### `esmt_library/data/esmt_library_demo.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<!-- Données de démonstration : chargées uniquement si la base est créée avec les démos. -->
<odoo>
    <!-- Utilisateurs de démonstration -->
    <record id="user_demo_student" model="res.users">
        <field name="name">Aminata DIOP</field>
        <field name="login">etudiant</field>
        <field name="password">etudiant</field>
        <field name="email">aminata.diop@esmt.sn</field>
        <field name="group_ids" eval="[Command.set([ref('esmt_library.group_library_reader')])]"/>
    </record>
    <record id="user_demo_librarian" model="res.users">
        <field name="name">Moussa NDIAYE</field>
        <field name="login">bibliothecaire</field>
        <field name="password">bibliothecaire</field>
        <field name="email">moussa.ndiaye@esmt.sn</field>
        <field name="group_ids" eval="[Command.set([ref('esmt_library.group_library_librarian')])]"/>
    </record>

    <!-- Éditeurs : de simples contacts marqués comme éditeurs -->
    <record id="publisher_pud" model="res.partner">
        <field name="name">Presses Universitaires de Dakar</field>
        <field name="is_company" eval="True"/>
        <field name="is_library_publisher" eval="True"/>
        <field name="city">Dakar</field>
        <field name="country_id" ref="base.sn"/>
    </record>
    <record id="publisher_esmt" model="res.partner">
        <field name="name">Éditions ESMT</field>
        <field name="is_company" eval="True"/>
        <field name="is_library_publisher" eval="True"/>
        <field name="city">Dakar</field>
        <field name="country_id" ref="base.sn"/>
    </record>

    <!-- Auteurs -->
    <record id="author_fall" model="esmt.library.author">
        <field name="first_name">Ibrahima</field>
        <field name="last_name">Fall</field>
        <field name="institution">ESMT Dakar</field>
    </record>
    <record id="author_sarr" model="esmt.library.author">
        <field name="first_name">Fatou</field>
        <field name="last_name">Sarr</field>
        <field name="institution">ESMT Dakar</field>
    </record>
    <record id="author_ba" model="esmt.library.author">
        <field name="first_name">Ousmane</field>
        <field name="last_name">Ba</field>
        <field name="institution">ESMT Dakar</field>
    </record>

    <!-- Mots-clés -->
    <record id="tag_odoo" model="esmt.library.tag"><field name="name">Odoo</field><field name="color">1</field></record>
    <record id="tag_erp" model="esmt.library.tag"><field name="name">ERP</field><field name="color">2</field></record>
    <record id="tag_5g" model="esmt.library.tag"><field name="name">5G</field><field name="color">3</field></record>
    <record id="tag_security" model="esmt.library.tag"><field name="name">Sécurité</field><field name="color">4</field></record>

    <!-- Usagers -->
    <record id="member_student" model="esmt.library.member">
        <field name="name">Aminata DIOP</field>
        <field name="registration_number">ESMT-2025-0142</field>
        <field name="category_id" ref="member_category_student"/>
        <field name="user_id" ref="user_demo_student"/>
        <field name="program">Licence Télécommunications et Réseaux</field>
        <field name="email">aminata.diop@esmt.sn</field>
        <field name="date_expiry" eval="(DateTime.today() + relativedelta(months=10)).strftime('%Y-%m-%d')"/>
    </record>
    <record id="member_teacher" model="esmt.library.member">
        <field name="name">Ibrahima FALL</field>
        <field name="registration_number">ENS-0021</field>
        <field name="category_id" ref="member_category_teacher"/>
        <field name="program">Département Informatique</field>
    </record>
    <record id="member_external" model="esmt.library.member">
        <field name="name">Cheikh SECK</field>
        <field name="category_id" ref="member_category_external"/>
        <field name="date_expiry" eval="(DateTime.today() + relativedelta(months=1)).strftime('%Y-%m-%d')"/>
    </record>

    <!-- Ressources -->
    <record id="resource_odoo_book" model="esmt.library.resource">
        <field name="name">Développement de modules Odoo 20</field>
        <field name="subtitle">De l'analyse Merise à l'application</field>
        <field name="resource_type">book</field>
        <field name="category_id" ref="category_it_erp"/>
        <field name="discipline_ids" eval="[Command.set([ref('discipline_computer_science')])]"/>
        <field name="tag_ids" eval="[Command.set([ref('tag_odoo'), ref('tag_erp')])]"/>
        <field name="publisher_id" ref="publisher_esmt"/>
        <field name="publication_year">2026</field>
        <field name="isbn">978-2-0000-0001-1</field>
        <field name="page_count">320</field>
        <field name="access_level">open</field>
        <field name="abstract"><![CDATA[<p>Guide pratique de conception et de développement de modules Odoo 20.</p>]]></field>
        <field name="contribution_ids" eval="[Command.create({'author_id': ref('author_fall'), 'role': 'author'})]"/>
    </record>
    <record id="file_odoo_book" model="esmt.library.file">
        <field name="name">Texte intégral</field>
        <field name="resource_id" ref="resource_odoo_book"/>
        <field name="file_name">odoo20_developpement.pdf</field>
        <field name="datas" type="bytes" file="esmt_library/static/demo/odoo20_developpement.pdf"/>
    </record>

    <record id="resource_5g_thesis" model="esmt.library.resource">
        <field name="name">Déploiement de la 5G au Sénégal : enjeux et dimensionnement</field>
        <field name="resource_type">thesis_master</field>
        <field name="category_id" ref="category_telecom_mobile"/>
        <field name="discipline_ids" eval="[Command.set([ref('discipline_telecom'), ref('discipline_networks')])]"/>
        <field name="tag_ids" eval="[Command.set([ref('tag_5g')])]"/>
        <field name="publication_year">2025</field>
        <field name="institution">ESMT Dakar</field>
        <field name="access_level">restricted</field>
        <field name="license_count">1</field>
        <field name="contribution_ids" eval="[
            Command.create({'author_id': ref('author_ba'), 'role': 'author', 'sequence': 1}),
            Command.create({'author_id': ref('author_sarr'), 'role': 'supervisor', 'sequence': 2}),
        ]"/>
    </record>
    <record id="file_5g_thesis" model="esmt.library.file">
        <field name="name">Mémoire</field>
        <field name="resource_id" ref="resource_5g_thesis"/>
        <field name="file_name">memoire_5g.pdf</field>
        <field name="datas" type="bytes" file="esmt_library/static/demo/memoire_5g.pdf"/>
    </record>

    <record id="resource_security_course" model="esmt.library.resource">
        <field name="name">Sécurité des réseaux</field>
        <field name="subtitle">Support de cours Master 1</field>
        <field name="resource_type">course</field>
        <field name="category_id" ref="category_it_security"/>
        <field name="discipline_ids" eval="[Command.set([ref('discipline_security')])]"/>
        <field name="tag_ids" eval="[Command.set([ref('tag_security')])]"/>
        <field name="publication_year">2026</field>
        <field name="access_level">consult</field>
        <field name="allowed_member_category_ids" eval="[Command.set([ref('member_category_student'), ref('member_category_teacher')])]"/>
        <field name="contribution_ids" eval="[Command.create({'author_id': ref('author_sarr'), 'role': 'author'})]"/>
    </record>
    <record id="file_security_course" model="esmt.library.file">
        <field name="name">Support de cours</field>
        <field name="resource_id" ref="resource_security_course"/>
        <field name="file_name">cours_securite.pdf</field>
        <field name="datas" type="bytes" file="esmt_library/static/demo/cours_securite.pdf"/>
    </record>

    <record id="resource_draft_thesis" model="esmt.library.resource">
        <field name="name">Architecture SDN pour les opérateurs ouest-africains</field>
        <field name="resource_type">thesis_phd</field>
        <field name="category_id" ref="category_telecom"/>
        <field name="access_level">confidential</field>
        <field name="contribution_ids" eval="[Command.create({'author_id': ref('author_ba'), 'role': 'author'})]"/>
    </record>

    <!-- Publication des ressources qui ont un fichier (appel de méthode) -->
    <function model="esmt.library.resource" name="action_publish"
              eval="[[ref('resource_odoo_book'), ref('resource_5g_thesis'), ref('resource_security_course')]]"/>

    <!-- Un emprunt en cours : la seule licence du mémoire est prise -->
    <record id="loan_teacher_5g" model="esmt.library.loan">
        <field name="member_id" ref="member_teacher"/>
        <field name="resource_id" ref="resource_5g_thesis"/>
        <field name="date_start" eval="(DateTime.today() - relativedelta(days=3)).strftime('%Y-%m-%d')"/>
    </record>
    <function model="esmt.library.loan" name="action_confirm" eval="[[ref('loan_teacher_5g')]]"/>
</odoo>
```

### `esmt_library/data/ir_cron_data.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <record id="ir_cron_expire_loans" model="ir.cron">
        <field name="name">Bibliothèque : expiration des emprunts échus</field>
        <field name="model_id" ref="model_esmt_library_loan"/>
        <field name="state">code</field>
        <field name="code">model._cron_expire_loans()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">days</field>
    </record>
    <record id="ir_cron_expire_reservations" model="ir.cron">
        <field name="name">Bibliothèque : expiration des réservations non retirées</field>
        <field name="model_id" ref="model_esmt_library_reservation"/>
        <field name="state">code</field>
        <field name="code">model._cron_expire_reservations()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">days</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_access_log_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_access_log_view_list" model="ir.ui.view">
        <field name="name">esmt.library.access.log.list</field>
        <field name="model">esmt.library.access.log</field>
        <field name="arch" type="xml">
            <list string="Journal des accès" create="0" edit="0">
                <field name="access_date"/>
                <field name="access_type" widget="badge"/>
                <field name="resource_id"/>
                <field name="file_id" optional="hide"/>
                <field name="member_id"/>
                <field name="member_category_id" optional="show"/>
                <field name="ip_address" optional="hide"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_access_log_view_pivot" model="ir.ui.view">
        <field name="name">esmt.library.access.log.pivot</field>
        <field name="model">esmt.library.access.log</field>
        <field name="arch" type="xml">
            <pivot string="Accès">
                <field name="category_id" type="row"/>
                <field name="access_type" type="col"/>
            </pivot>
        </field>
    </record>

    <record id="esmt_library_access_log_view_graph" model="ir.ui.view">
        <field name="name">esmt.library.access.log.graph</field>
        <field name="model">esmt.library.access.log</field>
        <field name="arch" type="xml">
            <graph string="Accès" type="line">
                <field name="access_date" interval="day"/>
                <field name="access_type"/>
            </graph>
        </field>
    </record>

    <record id="esmt_library_access_log_view_search" model="ir.ui.view">
        <field name="name">esmt.library.access.log.search</field>
        <field name="model">esmt.library.access.log</field>
        <field name="arch" type="xml">
            <search>
                <field name="resource_id"/>
                <field name="member_id"/>
                <filter string="Consultations" name="views" domain="[('access_type', '=', 'view')]"/>
                <filter string="Téléchargements" name="downloads" domain="[('access_type', '=', 'download')]"/>
                <separator/>
                <filter string="Date" name="filter_access_date" date="access_date"/>
                <group>
                    <filter string="Ressource" name="group_resource" context="{'group_by': 'resource_id'}"/>
                    <filter string="Catégorie d'usager" name="group_member_category" context="{'group_by': 'member_category_id'}"/>
                </group>
            </search>
        </field>
    </record>

    <record id="esmt_library_access_log_action" model="ir.actions.act_window">
        <field name="name">Journal des accès</field>
        <field name="res_model">esmt.library.access.log</field>
        <field name="view_mode">list,pivot,graph</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_author_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_author_view_list" model="ir.ui.view">
        <field name="name">esmt.library.author.list</field>
        <field name="model">esmt.library.author</field>
        <field name="arch" type="xml">
            <list string="Auteurs">
                <field name="name"/>
                <field name="institution"/>
                <field name="email"/>
                <field name="orcid" optional="hide"/>
                <field name="resource_count"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_author_view_form" model="ir.ui.view">
        <field name="name">esmt.library.author.form</field>
        <field name="model">esmt.library.author</field>
        <field name="arch" type="xml">
            <form string="Auteur">
                <sheet>
                    <div class="oe_button_box" name="button_box">
                        <button name="action_view_resources" type="object" class="oe_stat_button" icon="fa-book">
                            <field name="resource_count" widget="statinfo" string="Ressources"/>
                        </button>
                    </div>
                    <widget name="web_ribbon" title="Archivé" bg_color="text-bg-danger" invisible="active"/>
                    <div class="oe_title">
                        <h1><field name="name" readonly="1" placeholder="Nom complet"/></h1>
                    </div>
                    <group>
                        <group>
                            <field name="first_name"/>
                            <field name="last_name"/>
                            <field name="active" invisible="1"/>
                        </group>
                        <group>
                            <field name="institution"/>
                            <field name="email" widget="email"/>
                            <field name="orcid"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Contributions" name="contributions">
                            <field name="contribution_ids" readonly="1">
                                <list>
                                    <field name="resource_id"/>
                                    <field name="role"/>
                                </list>
                            </field>
                        </page>
                        <page string="Biographie" name="biography">
                            <field name="biography"/>
                        </page>
                    </notebook>
                </sheet>
            </form>
        </field>
    </record>

    <record id="esmt_library_author_view_search" model="ir.ui.view">
        <field name="name">esmt.library.author.search</field>
        <field name="model">esmt.library.author</field>
        <field name="arch" type="xml">
            <search>
                <field name="name"/>
                <field name="institution"/>
                <filter string="Archivés" name="inactive" domain="[('active', '=', False)]"/>
                <filter string="Institution" name="group_institution" context="{'group_by': 'institution'}"/>
            </search>
        </field>
    </record>

    <record id="esmt_library_author_action" model="ir.actions.act_window">
        <field name="name">Auteurs et contributeurs</field>
        <field name="res_model">esmt.library.author</field>
        <field name="view_mode">list,form</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_category_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_category_view_list" model="ir.ui.view">
        <field name="name">esmt.library.category.list</field>
        <field name="model">esmt.library.category</field>
        <field name="arch" type="xml">
            <list string="Catégories">
                <field name="complete_name"/>
                <field name="code"/>
                <field name="resource_count"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_category_view_form" model="ir.ui.view">
        <field name="name">esmt.library.category.form</field>
        <field name="model">esmt.library.category</field>
        <field name="arch" type="xml">
            <form string="Catégorie">
                <sheet>
                    <widget name="web_ribbon" title="Archivée" bg_color="text-bg-danger" invisible="active"/>
                    <group>
                        <group>
                            <field name="name"/>
                            <field name="code"/>
                            <field name="parent_id"/>
                            <field name="active" invisible="1"/>
                        </group>
                        <group>
                            <field name="resource_count"/>
                        </group>
                    </group>
                    <field name="description" placeholder="Périmètre de la catégorie..."/>
                    <notebook>
                        <page string="Sous-catégories" name="children">
                            <field name="child_ids">
                                <list editable="bottom">
                                    <field name="name"/>
                                    <field name="code"/>
                                </list>
                            </field>
                        </page>
                    </notebook>
                </sheet>
            </form>
        </field>
    </record>

    <record id="esmt_library_category_view_search" model="ir.ui.view">
        <field name="name">esmt.library.category.search</field>
        <field name="model">esmt.library.category</field>
        <field name="arch" type="xml">
            <search>
                <field name="complete_name"/>
                <field name="code"/>
                <filter string="Archivées" name="inactive" domain="[('active', '=', False)]"/>
            </search>
        </field>
    </record>

    <record id="esmt_library_category_action" model="ir.actions.act_window">
        <field name="name">Catégories documentaires</field>
        <field name="res_model">esmt.library.category</field>
        <field name="view_mode">list,form</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_discipline_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_discipline_view_list" model="ir.ui.view">
        <field name="name">esmt.library.discipline.list</field>
        <field name="model">esmt.library.discipline</field>
        <field name="arch" type="xml">
            <list string="Disciplines" editable="bottom">
                <field name="name"/>
                <field name="code"/>
                <field name="active" widget="boolean_toggle"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_discipline_action" model="ir.actions.act_window">
        <field name="name">Disciplines</field>
        <field name="res_model">esmt.library.discipline</field>
        <field name="view_mode">list</field>
        <field name="context">{'active_test': False}</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_file_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_file_view_list" model="ir.ui.view">
        <field name="name">esmt.library.file.list</field>
        <field name="model">esmt.library.file</field>
        <field name="arch" type="xml">
            <list string="Fichiers numériques">
                <field name="resource_id"/>
                <field name="name"/>
                <field name="file_extension"/>
                <field name="file_size"/>
                <field name="version"/>
                <field name="access_level"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_file_view_form" model="ir.ui.view">
        <field name="name">esmt.library.file.form</field>
        <field name="model">esmt.library.file</field>
        <field name="arch" type="xml">
            <form string="Fichier numérique">
                <header>
                    <button name="action_open_view" type="object" string="Consulter" class="btn-primary" icon="fa-eye" invisible="not id"/>
                    <button name="action_download" type="object" string="Télécharger" icon="fa-download" invisible="not id or access_level != 'open'"/>
                </header>
                <sheet>
                    <group>
                        <group>
                            <field name="name"/>
                            <field name="resource_id"/>
                            <field name="datas" filename="file_name"/>
                            <field name="file_name" invisible="1"/>
                        </group>
                        <group>
                            <field name="file_extension"/>
                            <field name="file_size"/>
                            <field name="mimetype"/>
                            <field name="version"/>
                            <field name="is_main"/>
                            <field name="access_level"/>
                        </group>
                    </group>
                    <field name="description" placeholder="Remarques sur cette version du fichier..."/>
                </sheet>
            </form>
        </field>
    </record>

    <record id="esmt_library_file_action" model="ir.actions.act_window">
        <field name="name">Fichiers numériques</field>
        <field name="res_model">esmt.library.file</field>
        <field name="view_mode">list,form</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_loan_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_loan_view_list" model="ir.ui.view">
        <field name="name">esmt.library.loan.list</field>
        <field name="model">esmt.library.loan</field>
        <field name="arch" type="xml">
            <list string="Emprunts" decoration-danger="is_overdue" decoration-muted="state in ('returned', 'cancelled', 'expired')" sample="1">
                <field name="name"/>
                <field name="member_id"/>
                <field name="resource_id"/>
                <field name="date_start"/>
                <field name="date_due"/>
                <field name="date_return" optional="hide"/>
                <field name="extension_count" optional="hide"/>
                <field name="state" widget="badge"
                       decoration-info="state == 'draft'"
                       decoration-success="state == 'ongoing'"
                       decoration-warning="state == 'expired'"/>
                <field name="is_overdue" column_invisible="True"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_loan_view_form" model="ir.ui.view">
        <field name="name">esmt.library.loan.form</field>
        <field name="model">esmt.library.loan</field>
        <field name="arch" type="xml">
            <form string="Emprunt">
                <header>
                    <button name="action_confirm" type="object" string="Activer l'emprunt" class="btn-primary"
                            invisible="state != 'draft'" groups="esmt_library.group_library_librarian"/>
                    <button name="action_return" type="object" string="Restituer"
                            invisible="state != 'ongoing'" groups="esmt_library.group_library_librarian"/>
                    <button name="%(esmt_library_loan_extend_action)d" type="action" string="Prolonger"
                            invisible="state != 'ongoing'" groups="esmt_library.group_library_librarian"/>
                    <button name="action_cancel" type="object" string="Annuler"
                            invisible="state not in ('draft', 'ongoing')" groups="esmt_library.group_library_librarian"/>
                    <field name="state" widget="statusbar" statusbar_visible="draft,ongoing,returned"/>
                </header>
                <sheet>
                    <widget name="web_ribbon" title="En retard" bg_color="text-bg-danger" invisible="not is_overdue"/>
                    <div class="oe_title">
                        <h1><field name="name"/></h1>
                    </div>
                    <group>
                        <group>
                            <field name="member_id" readonly="state != 'draft'"/>
                            <field name="resource_id" readonly="state != 'draft'"/>
                        </group>
                        <group>
                            <field name="date_start" readonly="state != 'draft'"/>
                            <field name="date_due" readonly="state not in ('draft',)"/>
                            <field name="date_return" invisible="not date_return"/>
                            <field name="extension_count" invisible="not extension_count"/>
                            <field name="is_overdue" invisible="1"/>
                        </group>
                    </group>
                </sheet>
                <chatter/>
            </form>
        </field>
    </record>

    <record id="esmt_library_loan_view_calendar" model="ir.ui.view">
        <field name="name">esmt.library.loan.calendar</field>
        <field name="model">esmt.library.loan</field>
        <field name="arch" type="xml">
            <calendar string="Échéances" date_start="date_start" date_stop="date_due" color="state" mode="month" quick_create="0">
                <field name="member_id"/>
                <field name="resource_id"/>
            </calendar>
        </field>
    </record>

    <record id="esmt_library_loan_view_search" model="ir.ui.view">
        <field name="name">esmt.library.loan.search</field>
        <field name="model">esmt.library.loan</field>
        <field name="arch" type="xml">
            <search>
                <field name="name"/>
                <field name="member_id"/>
                <field name="resource_id"/>
                <filter string="En cours" name="ongoing" domain="[('state', '=', 'ongoing')]"/>
                <filter string="En retard" name="overdue"
                        domain="[('state', '=', 'ongoing'), ('date_due', '&lt;', context_today().strftime('%Y-%m-%d'))]"/>
                <filter string="Clos" name="closed" domain="[('state', 'in', ('returned', 'expired', 'cancelled'))]"/>
                <separator/>
                <filter string="Date de début" name="filter_date_start" date="date_start"/>
                <group>
                    <filter string="État" name="group_state" context="{'group_by': 'state'}"/>
                    <filter string="Usager" name="group_member" context="{'group_by': 'member_id'}"/>
                    <filter string="Ressource" name="group_resource" context="{'group_by': 'resource_id'}"/>
                </group>
            </search>
        </field>
    </record>

    <record id="esmt_library_loan_action" model="ir.actions.act_window">
        <field name="name">Emprunts</field>
        <field name="res_model">esmt.library.loan</field>
        <field name="view_mode">list,form,calendar</field>
        <field name="context">{'search_default_ongoing': 1}</field>
    </record>

    <!-- Espace lecteur : les règles d'accès limitent déjà la liste à ses emprunts -->
    <record id="esmt_library_loan_action_my" model="ir.actions.act_window">
        <field name="name">Mes emprunts</field>
        <field name="res_model">esmt.library.loan</field>
        <field name="view_mode">list,form</field>
        <field name="domain">[('member_id.user_id', '=', uid)]</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_member_category_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_member_category_view_list" model="ir.ui.view">
        <field name="name">esmt.library.member.category.list</field>
        <field name="model">esmt.library.member.category</field>
        <field name="arch" type="xml">
            <list string="Catégories d'usagers" editable="bottom">
                <field name="sequence" widget="handle"/>
                <field name="name"/>
                <field name="code"/>
                <field name="max_loans"/>
                <field name="loan_duration"/>
                <field name="max_reservations"/>
                <field name="can_download"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_member_category_action" model="ir.actions.act_window">
        <field name="name">Catégories d'usagers</field>
        <field name="res_model">esmt.library.member.category</field>
        <field name="view_mode">list</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_member_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_member_view_list" model="ir.ui.view">
        <field name="name">esmt.library.member.list</field>
        <field name="model">esmt.library.member</field>
        <field name="arch" type="xml">
            <list string="Usagers" decoration-muted="not is_card_valid">
                <field name="card_number"/>
                <field name="name"/>
                <field name="category_id"/>
                <field name="program" optional="show"/>
                <field name="email" optional="hide"/>
                <field name="date_expiry"/>
                <field name="active_loan_count"/>
                <field name="is_card_valid" column_invisible="True"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_member_view_kanban" model="ir.ui.view">
        <field name="name">esmt.library.member.kanban</field>
        <field name="model">esmt.library.member</field>
        <field name="arch" type="xml">
            <kanban sample="1">
                <templates>
                    <t t-name="card">
                        <field name="name" class="fw-bold fs-5"/>
                        <field name="card_number" class="text-muted"/>
                        <field name="category_id"/>
                        <footer>
                            <span class="badge text-bg-info" t-if="record.active_loan_count.raw_value">
                                <field name="active_loan_count"/> emprunt(s)
                            </span>
                            <field name="user_id" widget="many2one_avatar_user" class="ms-auto"/>
                        </footer>
                    </t>
                </templates>
            </kanban>
        </field>
    </record>

    <record id="esmt_library_member_view_form" model="ir.ui.view">
        <field name="name">esmt.library.member.form</field>
        <field name="model">esmt.library.member</field>
        <field name="arch" type="xml">
            <form string="Usager">
                <sheet>
                    <widget name="web_ribbon" title="Carte expirée" bg_color="text-bg-warning"
                            invisible="is_card_valid or not id"/>
                    <div class="oe_title">
                        <label for="name"/>
                        <h1><field name="name" placeholder="ex. Aminata DIOP"/></h1>
                        <field name="card_number" class="text-muted"/>
                    </div>
                    <group>
                        <group string="Identification">
                            <field name="registration_number"/>
                            <field name="category_id"/>
                            <field name="program"/>
                            <field name="user_id"/>
                        </group>
                        <group string="Coordonnées et validité">
                            <field name="email" widget="email"/>
                            <field name="phone" widget="phone"/>
                            <field name="date_expiry"/>
                            <field name="is_card_valid"/>
                            <field name="active" invisible="1"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Emprunts" name="loans">
                            <field name="loan_ids" readonly="1">
                                <list decoration-danger="is_overdue">
                                    <field name="name"/>
                                    <field name="resource_id"/>
                                    <field name="date_start"/>
                                    <field name="date_due"/>
                                    <field name="state" widget="badge"/>
                                    <field name="is_overdue" column_invisible="True"/>
                                </list>
                            </field>
                        </page>
                        <page string="Réservations" name="reservations">
                            <field name="reservation_ids" readonly="1">
                                <list>
                                    <field name="resource_id"/>
                                    <field name="date_request"/>
                                    <field name="state" widget="badge"/>
                                </list>
                            </field>
                        </page>
                    </notebook>
                </sheet>
                <chatter/>
            </form>
        </field>
    </record>

    <record id="esmt_library_member_view_search" model="ir.ui.view">
        <field name="name">esmt.library.member.search</field>
        <field name="model">esmt.library.member</field>
        <field name="arch" type="xml">
            <search>
                <field name="name" filter_domain="['|', '|', ('name', 'ilike', self), ('card_number', 'ilike', self), ('registration_number', 'ilike', self)]"/>
                <field name="category_id"/>
                <field name="program"/>
                <filter string="Avec emprunt en cours" name="with_loan" domain="[('loan_ids.state', '=', 'ongoing')]"/>
                <filter string="Archivés" name="inactive" domain="[('active', '=', False)]"/>
                <filter string="Catégorie" name="group_category" context="{'group_by': 'category_id'}"/>
            </search>
        </field>
    </record>

    <record id="esmt_library_member_action" model="ir.actions.act_window">
        <field name="name">Usagers</field>
        <field name="res_model">esmt.library.member</field>
        <field name="view_mode">list,kanban,form</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">Inscrire un premier usager</p>
            <p>Étudiants, enseignants, chercheurs : chaque usager reçoit un numéro de carte automatique.</p>
        </field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_menus.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Menu racine de l'application -->
    <menuitem id="esmt_library_menu_root" name="Bibliothèque" web_icon="esmt_library,static/description/icon.png"
              groups="group_library_reader" sequence="40"/>

    <!-- Catalogue -->
    <menuitem id="esmt_library_menu_catalog" name="Catalogue" parent="esmt_library_menu_root" sequence="10"/>
    <menuitem id="esmt_library_menu_resource" name="Ressources" parent="esmt_library_menu_catalog"
              action="esmt_library_resource_action" sequence="10"/>
    <menuitem id="esmt_library_menu_author" name="Auteurs" parent="esmt_library_menu_catalog"
              action="esmt_library_author_action" sequence="20"/>
    <menuitem id="esmt_library_menu_publisher" name="Éditeurs" parent="esmt_library_menu_catalog"
              action="res_partner_action_library_publisher" sequence="30" groups="group_library_librarian"/>
    <menuitem id="esmt_library_menu_file" name="Fichiers numériques" parent="esmt_library_menu_catalog"
              action="esmt_library_file_action" sequence="40" groups="group_library_librarian"/>

    <!-- Espace personnel du lecteur -->
    <menuitem id="esmt_library_menu_my" name="Mon espace" parent="esmt_library_menu_root" sequence="20"/>
    <menuitem id="esmt_library_menu_my_loans" name="Mes emprunts" parent="esmt_library_menu_my"
              action="esmt_library_loan_action_my" sequence="10"/>
    <menuitem id="esmt_library_menu_my_reservations" name="Mes réservations" parent="esmt_library_menu_my"
              action="esmt_library_reservation_action_my" sequence="20"/>

    <!-- Circulation (personnel) -->
    <menuitem id="esmt_library_menu_circulation" name="Circulation" parent="esmt_library_menu_root"
              sequence="30" groups="group_library_librarian"/>
    <menuitem id="esmt_library_menu_loan" name="Emprunts" parent="esmt_library_menu_circulation"
              action="esmt_library_loan_action" sequence="10"/>
    <menuitem id="esmt_library_menu_reservation" name="Réservations" parent="esmt_library_menu_circulation"
              action="esmt_library_reservation_action" sequence="20"/>
    <menuitem id="esmt_library_menu_member" name="Usagers" parent="esmt_library_menu_circulation"
              action="esmt_library_member_action" sequence="30"/>

    <!-- Rapports -->
    <menuitem id="esmt_library_menu_reporting" name="Rapports" parent="esmt_library_menu_root"
              sequence="40" groups="group_library_librarian"/>
    <menuitem id="esmt_library_menu_dashboard" name="Tableau de bord" parent="esmt_library_menu_reporting"
              action="esmt_library_activity_report_action" sequence="10"/>
    <menuitem id="esmt_library_menu_access_log" name="Journal des accès" parent="esmt_library_menu_reporting"
              action="esmt_library_access_log_action" sequence="20"/>

    <!-- Configuration -->
    <menuitem id="esmt_library_menu_config" name="Configuration" parent="esmt_library_menu_root"
              sequence="90" groups="group_library_librarian"/>
    <menuitem id="esmt_library_menu_category" name="Catégories documentaires" parent="esmt_library_menu_config"
              action="esmt_library_category_action" sequence="10"/>
    <menuitem id="esmt_library_menu_discipline" name="Disciplines" parent="esmt_library_menu_config"
              action="esmt_library_discipline_action" sequence="20"/>
    <menuitem id="esmt_library_menu_tag" name="Mots-clés" parent="esmt_library_menu_config"
              action="esmt_library_tag_action" sequence="30"/>
    <menuitem id="esmt_library_menu_member_category" name="Catégories d'usagers" parent="esmt_library_menu_config"
              action="esmt_library_member_category_action" sequence="40" groups="group_library_manager"/>
</odoo>
```

### `esmt_library/views/esmt_library_reservation_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_reservation_view_list" model="ir.ui.view">
        <field name="name">esmt.library.reservation.list</field>
        <field name="model">esmt.library.reservation</field>
        <field name="arch" type="xml">
            <list string="Réservations" decoration-success="state == 'available'" decoration-muted="state in ('done', 'expired', 'cancelled')">
                <field name="date_request"/>
                <field name="member_id"/>
                <field name="resource_id"/>
                <field name="queue_position"/>
                <field name="date_expiry"/>
                <field name="state" widget="badge"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_reservation_view_form" model="ir.ui.view">
        <field name="name">esmt.library.reservation.form</field>
        <field name="model">esmt.library.reservation</field>
        <field name="arch" type="xml">
            <form string="Réservation">
                <header>
                    <button name="action_convert_to_loan" type="object" string="Transformer en emprunt" class="btn-primary"
                            invisible="state != 'available'"/>
                    <button name="action_cancel" type="object" string="Annuler la réservation"
                            invisible="state not in ('waiting', 'available')"/>
                    <field name="state" widget="statusbar" statusbar_visible="waiting,available,done"/>
                </header>
                <sheet>
                    <group>
                        <group>
                            <field name="member_id" readonly="id"/>
                            <field name="resource_id" readonly="id"/>
                            <field name="date_request"/>
                        </group>
                        <group>
                            <field name="queue_position" invisible="state != 'waiting'"/>
                            <field name="date_available" invisible="not date_available"/>
                            <field name="date_expiry" invisible="not date_expiry"/>
                            <field name="loan_id" invisible="not loan_id"/>
                        </group>
                    </group>
                </sheet>
                <chatter/>
            </form>
        </field>
    </record>

    <record id="esmt_library_reservation_view_search" model="ir.ui.view">
        <field name="name">esmt.library.reservation.search</field>
        <field name="model">esmt.library.reservation</field>
        <field name="arch" type="xml">
            <search>
                <field name="member_id"/>
                <field name="resource_id"/>
                <filter string="Actives" name="active_reservations" domain="[('state', 'in', ('waiting', 'available'))]"/>
                <filter string="À retirer" name="available" domain="[('state', '=', 'available')]"/>
                <group>
                    <filter string="Ressource" name="group_resource" context="{'group_by': 'resource_id'}"/>
                    <filter string="État" name="group_state" context="{'group_by': 'state'}"/>
                </group>
            </search>
        </field>
    </record>

    <record id="esmt_library_reservation_action" model="ir.actions.act_window">
        <field name="name">Réservations</field>
        <field name="res_model">esmt.library.reservation</field>
        <field name="view_mode">list,form</field>
        <field name="context">{'search_default_active_reservations': 1}</field>
    </record>

    <record id="esmt_library_reservation_action_my" model="ir.actions.act_window">
        <field name="name">Mes réservations</field>
        <field name="res_model">esmt.library.reservation</field>
        <field name="view_mode">list,form</field>
        <field name="domain">[('member_id.user_id', '=', uid)]</field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_resource_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- ===================== Vue liste ===================== -->
    <record id="esmt_library_resource_view_list" model="ir.ui.view">
        <field name="name">esmt.library.resource.list</field>
        <field name="model">esmt.library.resource</field>
        <field name="arch" type="xml">
            <list string="Ressources" decoration-muted="state == 'draft'" sample="1">
                <field name="code"/>
                <field name="name"/>
                <field name="author_names"/>
                <field name="resource_type"/>
                <field name="category_id" optional="show"/>
                <field name="publication_year" options="{'enable_formatting': false}"/>
                <field name="access_level" widget="badge"
                       decoration-success="access_level == 'open'"
                       decoration-info="access_level == 'consult'"
                       decoration-warning="access_level == 'restricted'"
                       decoration-danger="access_level == 'confidential'"/>
                <field name="view_count" optional="hide"/>
                <field name="download_count" optional="hide"/>
                <field name="state" widget="badge" optional="show" groups="esmt_library.group_library_librarian"/>
            </list>
        </field>
    </record>

    <!-- ===================== Vue kanban ===================== -->
    <record id="esmt_library_resource_view_kanban" model="ir.ui.view">
        <field name="name">esmt.library.resource.kanban</field>
        <field name="model">esmt.library.resource</field>
        <field name="arch" type="xml">
            <kanban sample="1">
                <templates>
                    <t t-name="card" class="flex-row">
                        <aside class="o_esmt_library_cover me-2">
                            <field name="image_128" widget="image" options="{'img_class': 'object-fit-cover'}" alt="Couverture"/>
                        </aside>
                        <main>
                            <field name="name" class="fw-bold fs-5"/>
                            <field name="author_names" class="text-muted"/>
                            <div>
                                <field name="resource_type"/>
                                <span t-if="record.publication_year.raw_value"> - <t t-out="record.publication_year.raw_value"/></span>
                            </div>
                            <field name="tag_ids" widget="many2many_tags" options="{'color_field': 'color'}"/>
                            <footer>
                                <field name="access_level" widget="badge"
                                       decoration-success="access_level == 'open'"
                                       decoration-warning="access_level == 'restricted'"/>
                                <span class="ms-auto text-muted small" t-if="record.access_level.raw_value == 'restricted'">
                                    <field name="available_license_count"/> licence(s) libre(s)
                                </span>
                            </footer>
                        </main>
                    </t>
                </templates>
            </kanban>
        </field>
    </record>

    <!-- ===================== Vue formulaire ===================== -->
    <record id="esmt_library_resource_view_form" model="ir.ui.view">
        <field name="name">esmt.library.resource.form</field>
        <field name="model">esmt.library.resource</field>
        <field name="arch" type="xml">
            <form string="Ressource">
                <header>
                    <button name="action_publish" type="object" string="Publier" class="btn-primary"
                            invisible="state != 'draft'" groups="esmt_library.group_library_librarian"/>
                    <button name="action_set_draft" type="object" string="Remettre en brouillon"
                            invisible="state != 'published'" groups="esmt_library.group_library_librarian"/>
                    <button name="action_borrow" type="object" string="Emprunter" class="btn-primary" icon="fa-book"
                            invisible="state != 'published' or access_level != 'restricted' or available_license_count == 0"/>
                    <button name="action_reserve" type="object" string="Réserver" icon="fa-clock-o"
                            invisible="state != 'published' or access_level != 'restricted' or available_license_count &gt; 0"/>
                    <field name="state" widget="statusbar" statusbar_visible="draft,published"/>
                </header>
                <sheet>
                    <div class="oe_button_box" name="button_box">
                        <button name="action_view_loans" type="object" class="oe_stat_button" icon="fa-exchange"
                                groups="esmt_library.group_library_librarian">
                            <field name="active_loan_count" widget="statinfo" string="Emprunts en cours"/>
                        </button>
                        <button name="action_view_access_logs" type="object" class="oe_stat_button" icon="fa-eye"
                                groups="esmt_library.group_library_librarian">
                            <field name="view_count" widget="statinfo" string="Consultations"/>
                        </button>
                        <button name="action_view_access_logs" type="object" class="oe_stat_button" icon="fa-download"
                                groups="esmt_library.group_library_librarian">
                            <field name="download_count" widget="statinfo" string="Téléchargements"/>
                        </button>
                    </div>
                    <widget name="web_ribbon" title="Archivée" bg_color="text-bg-danger" invisible="active"/>
                    <field name="image_1920" widget="image" class="oe_avatar" options="{'preview_image': 'image_128'}"/>
                    <div class="oe_title">
                        <field name="code" class="text-muted"/>
                        <h1><field name="name" placeholder="Titre de la ressource"/></h1>
                        <h4><field name="subtitle" placeholder="Sous-titre"/></h4>
                    </div>
                    <group>
                        <group string="Description">
                            <field name="resource_type"/>
                            <field name="author_names"/>
                            <field name="publisher_id" context="{'default_is_library_publisher': True, 'default_is_company': True}"
                                   invisible="resource_type in ('thesis_master', 'thesis_phd')"/>
                            <field name="publication_year" options="{'enable_formatting': false}"/>
                            <field name="language"/>
                            <field name="page_count"/>
                        </group>
                        <group string="Classement">
                            <field name="category_id"/>
                            <field name="discipline_ids" widget="many2many_tags"/>
                            <field name="tag_ids" widget="many2many_tags" options="{'color_field': 'color'}"/>
                            <field name="isbn" invisible="resource_type not in ('book', 'report')"/>
                            <field name="issn" invisible="resource_type not in ('journal', 'article')"/>
                            <field name="doi" invisible="resource_type not in ('article', 'thesis_phd')"/>
                            <field name="active" invisible="1"/>
                        </group>
                        <group string="Soutenance" invisible="resource_type not in ('thesis_master', 'thesis_phd')">
                            <field name="institution"/>
                            <field name="defense_date"/>
                        </group>
                        <group string="Accès et diffusion">
                            <field name="access_level"/>
                            <field name="allowed_member_category_ids" widget="many2many_tags"
                                   groups="esmt_library.group_library_librarian"/>
                            <field name="license_count" invisible="access_level != 'restricted'"
                                   groups="esmt_library.group_library_librarian"/>
                            <field name="available_license_count" invisible="access_level != 'restricted'"/>
                            <field name="waiting_reservation_count" invisible="access_level != 'restricted'"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Résumé" name="abstract">
                            <field name="abstract" placeholder="Résumé de la ressource..."/>
                        </page>
                        <page string="Auteurs et contributeurs" name="contributions">
                            <field name="contribution_ids">
                                <list editable="bottom">
                                    <field name="sequence" widget="handle"/>
                                    <field name="author_id"/>
                                    <field name="role"/>
                                </list>
                            </field>
                        </page>
                        <page string="Fichiers numériques" name="files">
                            <field name="file_ids">
                                <list>
                                    <field name="sequence" widget="handle"/>
                                    <field name="name"/>
                                    <field name="file_extension"/>
                                    <field name="file_size"/>
                                    <field name="version"/>
                                    <field name="access_level" column_invisible="True"/>
                                    <button name="action_open_view" type="object" string="Consulter" icon="fa-eye"/>
                                    <button name="action_download" type="object" string="Télécharger" icon="fa-download"
                                            invisible="access_level != 'open'"/>
                                </list>
                            </field>
                        </page>
                    </notebook>
                </sheet>
                <chatter/>
            </form>
        </field>
    </record>

    <!-- ============ Vue recherche multicritère + panneau latéral ============ -->
    <record id="esmt_library_resource_view_search" model="ir.ui.view">
        <field name="name">esmt.library.resource.search</field>
        <field name="model">esmt.library.resource</field>
        <field name="arch" type="xml">
            <search string="Rechercher une ressource">
                <field name="name" string="Titre ou résumé"
                       filter_domain="['|', '|', ('name', 'ilike', self), ('subtitle', 'ilike', self), ('abstract', 'ilike', self)]"/>
                <field name="contribution_ids" string="Auteur" filter_domain="[('contribution_ids.author_id.name', 'ilike', self)]"/>
                <field name="tag_ids" string="Mot-clé"/>
                <field name="code"/>
                <field name="isbn"/>
                <field name="publisher_id"/>
                <field name="discipline_ids"/>
                <field name="publication_year"/>
                <separator/>
                <filter string="Libre accès" name="open" domain="[('access_level', '=', 'open')]"/>
                <filter string="Consultation seule" name="consult" domain="[('access_level', '=', 'consult')]"/>
                <filter string="Accès restreint" name="restricted" domain="[('access_level', '=', 'restricted')]"/>
                <separator/>
                <filter string="Publiées" name="published" domain="[('state', '=', 'published')]"/>
                <filter string="Brouillons" name="draft" domain="[('state', '=', 'draft')]"/>
                <separator/>
                <filter string="Mémoires et thèses" name="theses"
                        domain="[('resource_type', 'in', ('thesis_master', 'thesis_phd'))]"/>
                <filter string="Archivées" name="inactive" domain="[('active', '=', False)]"/>
                <group>
                    <filter string="Type" name="group_type" context="{'group_by': 'resource_type'}"/>
                    <filter string="Catégorie" name="group_category" context="{'group_by': 'category_id'}"/>
                    <filter string="Année" name="group_year" context="{'group_by': 'publication_year'}"/>
                    <filter string="Niveau d'accès" name="group_access" context="{'group_by': 'access_level'}"/>
                </group>
                <searchpanel>
                    <field name="category_id" icon="fa-folder" enable_counters="1"/>
                    <field name="resource_type" icon="fa-book" select="multi" enable_counters="1"/>
                </searchpanel>
            </search>
        </field>
    </record>

    <!-- ===================== Actions ===================== -->
    <record id="esmt_library_resource_action" model="ir.actions.act_window">
        <field name="name">Catalogue</field>
        <field name="res_model">esmt.library.resource</field>
        <field name="view_mode">kanban,list,form</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">Cataloguer une première ressource</p>
            <p>Livres, mémoires, thèses, rapports, revues, articles et supports pédagogiques.</p>
        </field>
    </record>
</odoo>
```

### `esmt_library/views/esmt_library_tag_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="esmt_library_tag_view_list" model="ir.ui.view">
        <field name="name">esmt.library.tag.list</field>
        <field name="model">esmt.library.tag</field>
        <field name="arch" type="xml">
            <list string="Mots-clés" editable="bottom">
                <field name="name"/>
                <field name="color" widget="color_picker"/>
            </list>
        </field>
    </record>

    <record id="esmt_library_tag_action" model="ir.actions.act_window">
        <field name="name">Mots-clés</field>
        <field name="res_model">esmt.library.tag</field>
        <field name="view_mode">list</field>
    </record>
</odoo>
```

### `esmt_library/views/res_partner_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Héritage de vue : on ajoute un bouton et une case à cocher
         dans la fiche contact native, ancrés sur des noms stables. -->
    <record id="view_partner_form" model="ir.ui.view">
        <field name="name">res.partner.form.inherit.esmt.library</field>
        <field name="model">res.partner</field>
        <field name="inherit_id" ref="base.view_partner_form"/>
        <field name="arch" type="xml">
            <div name="button_box" position="inside">
                <button name="action_view_library_resources" type="object" class="oe_stat_button" icon="fa-book"
                        invisible="not is_library_publisher" groups="esmt_library.group_library_reader">
                    <field name="library_resource_count" widget="statinfo" string="Publications"/>
                </button>
            </div>
            <field name="category_id" position="after">
                <field name="is_library_publisher" groups="esmt_library.group_library_librarian"/>
            </field>
        </field>
    </record>

    <record id="res_partner_action_library_publisher" model="ir.actions.act_window">
        <field name="name">Éditeurs</field>
        <field name="res_model">res.partner</field>
        <field name="view_mode">list,kanban,form</field>
        <field name="domain">[('is_library_publisher', '=', True)]</field>
        <field name="context">{'default_is_library_publisher': True, 'default_is_company': True}</field>
    </record>
</odoo>
```

### `esmt_library/tests/__init__.py`

```python
from . import test_library_circulation
from . import test_library_access
```

### `esmt_library/tests/common.py`

```python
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
```

### `esmt_library/tests/test_library_access.py`

```python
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
```

### `esmt_library/tests/test_library_circulation.py`

```python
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
```

### `esmt_library/static/demo/cours_securite.pdf`

Fichier binaire, fourni dans l'archive zip.

### `esmt_library/static/demo/memoire_5g.pdf`

Fichier binaire, fourni dans l'archive zip.

### `esmt_library/static/demo/odoo20_developpement.pdf`

Fichier binaire, fourni dans l'archive zip.

### `esmt_library/static/description/icon.png`

Fichier binaire, fourni dans l'archive zip.

