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
