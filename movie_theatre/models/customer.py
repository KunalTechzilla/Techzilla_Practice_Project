from odoo import models, fields, api

class MovieCustomer(models.Model):
    _name = 'movie.customer'
    _description = 'Customer'
    _rec_name = 'name'

    name = fields.Char(string='Name', required=True)
    mobile = fields.Char(string='Mobile')
    email = fields.Char(string='Email')
    ticket_ids = fields.One2many('movie.ticket', 'customer_id', string='Tickets')

    def action_view_tickets(self):

        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Tickets',
            'res_model': 'movie.ticket',
            'view_mode': 'list,form',
            'domain': [('customer_id', '=', self.id)],
            'context': {'default_customer_id': self.id},
        }