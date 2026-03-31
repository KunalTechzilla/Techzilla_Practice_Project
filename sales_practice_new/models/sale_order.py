from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    @api.onchange('product_id')
    def _onchange_product_check_access_control(self):
        if not self.product_id or not self.order_id:
            return

        customer_rec = self.order_id.partner_id
        if not customer_rec or not customer_rec.product_access_control:
            return

        approved_items = customer_rec.approved_product_list
        selected_tmpl = self.product_id.product_tmpl_id

        if selected_tmpl not in approved_items:
            self.product_id = False
            approved_names = '\n'.join('• ' + item.name for item in approved_items) or '(none configured)'
            return {
                'warning': {
                    'title': 'Product Not Approved',
                    'message': (
                        'This product is not in the approved list for "%s".\n\n'
                        'Approved Products:\n%s'
                    ) % (customer_rec.name, approved_names),
                }
            }

    @api.constrains('product_id', 'order_id')
    def _validate_product_access_for_customer(self):
        for order_line in self:
            if not order_line.product_id or not order_line.order_id:
                continue

            customer_rec = order_line.order_id.partner_id
            if not customer_rec or not customer_rec.product_access_control:
                continue

            approved_items = customer_rec.approved_product_list

            if not approved_items:
                raise ValidationError(
                    'Customer "%s" has product access control enabled '
                    'but no approved products are defined.\n'
                    'Please add approved products in the customer record first.' % customer_rec.name
                )

            if order_line.product_id.product_tmpl_id not in approved_items:
                approved_names = '\n'.join('• ' + item.name for item in approved_items)
                raise ValidationError(
                    'Product "%s" is not approved for customer "%s".\n\n'
                    'Approved products:\n%s' % (
                        order_line.product_id.name,
                        customer_rec.name,
                        approved_names,
                    )
                )


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    has_access_control = fields.Boolean(
        string='Access Control Active',
        compute='_compute_has_access_control',
        store=False,
    )

    @api.depends('partner_id', 'partner_id.product_access_control')
    def _compute_has_access_control(self):
        for sale_rec in self:
            sale_rec.has_access_control = bool(
                sale_rec.partner_id and sale_rec.partner_id.product_access_control
            )

    def action_confirm(self):
        for sale_rec in self:
            customer_rec = sale_rec.partner_id
            if not customer_rec or not customer_rec.product_access_control:
                continue

            approved_items = customer_rec.approved_product_list

            if not approved_items:
                raise UserError(
                    'Cannot confirm order.\n'
                    'Customer "%s" has product access control ON '
                    'but no approved products are defined.' % customer_rec.name
                )

            for order_line in sale_rec.order_line:
                if order_line.product_id and order_line.product_id.product_tmpl_id not in approved_items:
                    approved_names = ', '.join(approved_items.mapped('name'))
                    raise UserError(
                        'Cannot confirm order.\n'
                        'Product "%s" is not approved for customer "%s".\n\n'
                        'Approved: %s' % (
                            order_line.product_id.name,
                            customer_rec.name,
                            approved_names,
                        )
                    )

        return super(SaleOrder, self).action_confirm()
