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
