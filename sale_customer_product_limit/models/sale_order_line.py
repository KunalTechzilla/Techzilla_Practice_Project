# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    allowed_product_ids = fields.Many2many(
        comodel_name='product.product',
        related='partner_id.allowed_product_ids',
        string='Customer Allowed Products',
        store=False,
    )

    has_product_restriction = fields.Boolean(
        compute='_compute_has_product_restriction',
        store=False,
    )

    @api.depends('partner_id', 'partner_id.allowed_product_ids')
    def _compute_has_product_restriction(self):
        for order in self:
            order.has_product_restriction = bool(
                order.partner_id and order.partner_id.allowed_product_ids
            )

    @api.onchange('partner_id')
    def _onchange_partner_clear_lines(self):
        if self.order_line:
            self.order_line = [(5, 0, 0)]


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    # Redefine product_id with a dynamic domain
    product_id = fields.Many2one(
        comodel_name='product.product',
        string='Product',
        domain="[('id', 'in', parent.allowed_product_ids)] if parent.allowed_product_ids else [('sale_ok', '=', True)]",
        change_default=True,
        ondelete='restrict',
        check_company=True,
        index=True,
    )

    @api.constrains('product_id', 'order_id')
    def _check_product_allowed_for_customer(self):
        """Hard database-level block."""
        for line in self:
            partner = line.order_id.partner_id
            if not partner or not partner.allowed_product_ids:
                continue
            if line.product_id and line.product_id not in partner.allowed_product_ids:
                allowed_names = ', '.join(partner.allowed_product_ids.mapped('display_name'))
                raise ValidationError(
                    f'Product "{line.product_id.display_name}" is not allowed for '
                    f'customer "{partner.name}".\n'
                    f'Allowed product(s): {allowed_names}'
                )
