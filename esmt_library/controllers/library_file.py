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
