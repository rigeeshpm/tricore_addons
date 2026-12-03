from odoo import api, fields, models, tools


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    attn = fields.Char(string="Attn")
    validity = fields.Char(string="Validity")
    narration = fields.Text("Narration")
    partner_id = fields.Many2one(
        'res.partner', string='Vendor', required=True, change_default=True,
        tracking=True, check_company=True, index=True,
        help="You can find a vendor by its Name, TIN, Email or Internal Reference.",
        domain="[('supplier_rank','>',0)]"
    )

class PurchaseorderLine(models.Model):
    _inherit = "purchase.order.line"

    def _compute_label_without_default_code(self):
        for line in self:
            label = line.label or ''
            default_code = line.product_id.default_code
            if default_code:
                prefix = f'[{default_code}]'
                if label.startswith(prefix):
                    label = label[len(prefix):]
            return label


