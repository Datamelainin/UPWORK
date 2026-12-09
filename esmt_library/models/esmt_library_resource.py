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
        loan = self.env['esmt.library.loan'].sudo().create({'member_id': member.id, 'resource_id': self.id})
        loan.action_confirm()
        return loan._get_records_action()

    def action_reserve(self):
        self.ensure_one()
        self.check_access('read')
        member = self.env['esmt.library.member']._get_current_member()
        reservation = self.env['esmt.library.reservation'].create({'member_id': member.id, 'resource_id': self.id})
        return reservation._get_records_action()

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
