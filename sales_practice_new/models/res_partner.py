from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ResPartner(models.Model):
    _inherit = 'res.partner'

    product_access_control = fields.Boolean(
        string='Activate Product Access Control',
        default=False
    )

    approved_product_list = fields.Many2many(
        'product.template',
        'partner_approved_product_rel',
        'partner_record_id',
        'approved_tmpl_id',
        string='Approved Products'
    )

    approved_product_count = fields.Integer(
        string='Approved Product Count',
        compute='_compute_approved_product_count',
        store=False,
    )

    @api.depends('approved_product_list')
    def _compute_approved_product_count(self):
        for rec in self:
            rec.approved_product_count = len(rec.approved_product_list)