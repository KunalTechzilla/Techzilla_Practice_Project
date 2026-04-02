# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ResPartner(models.Model):
    _inherit = 'res.partner'

    allowed_product_ids = fields.Many2many(
        comodel_name='product.product',
        relation='partner_allowed_product_rel',
        column1='partner_id',
        column2='product_id',
        string='Allowed Products',
        help='Select up to 2 products this customer is allowed to order.',
    )

    allowed_product_count = fields.Integer(
        string='Allowed Product Count',
        compute='_compute_allowed_product_count',
        store=True,
    )

    @api.depends('allowed_product_ids')
    def _compute_allowed_product_count(self):
        for partner in self:
            partner.allowed_product_count = len(partner.allowed_product_ids)

    @api.constrains('allowed_product_ids')
    def _check_max_two_products(self):
        for partner in self:
            if len(partner.allowed_product_ids) > 2:
                raise ValidationError(
                    'A customer can have at most 2 allowed products. '
                    f'Please remove some products from "{partner.name}".'
                )
