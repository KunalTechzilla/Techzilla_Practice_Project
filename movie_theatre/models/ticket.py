from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class MovieTicket(models.Model):
    _name = 'movie.ticket'
    _description = 'Ticket'
    _rec_name = 'ticket_number'
    _order = 'id desc'

    ticket_number = fields.Char(
        string='Ticket Number',
        required=True,
        copy=False,
        readonly=True,
        default='New'
    )

    movie_id = fields.Many2one(
        'movie.movie',
        string='Movie',
        required=True,
        domain="[('screen_ids', '!=', False)]"
    )

    screen_id = fields.Many2one(
        'movie.screen',
        string='Screen',
        required=True,
        domain="[('movie_id', '=', movie_id)]"
    )

    customer_id = fields.Many2one(
        'movie.customer',
        string='Customer',
        required=True
    )

    number_of_tickets = fields.Integer(
        string='Number of Tickets',
        required=True,
        default=1
    )

    total_amount = fields.Float(
        string='Total Amount',
        compute='_compute_total_amount',
        store=True
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled')
    ],
        string='State',
        default='draft',
        readonly=True,
        required=True
    )


    @api.depends('number_of_tickets', 'screen_id.price')
    def _compute_total_amount(self):
        for rec in self:
            rec.total_amount = rec.number_of_tickets * (rec.screen_id.price or 0.0)


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('ticket_number') or vals['ticket_number'] == 'New':
                vals['ticket_number'] = self.env['ir.sequence'].next_by_code('movie.ticket') or 'New'

        return super().create(vals_list)

    def write(self, vals):
        if 'ticket_number' in vals:
            vals.pop('ticket_number')
        return super().write(vals)


    def action_pay_ticket(self):
        self.ensure_one()

        if self.state == 'paid':
            raise ValidationError("Ticket is already paid.")

        return {
            'type': 'ir.actions.act_window',
            'name': 'Pay Ticket',
            'res_model': 'movie.payment.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_ticket_id': self.id},
        }


    def action_confirm_payment(self, payment_amount, payment_method):
        self.ensure_one()

        if self.state == 'paid':
            raise ValidationError("Ticket already paid.")

        if payment_amount != self.total_amount:
            raise ValidationError("Payment amount must match total amount.")


        self.write({
            'state': 'paid'
        })

        return True

    def action_cancel_ticket(self):
        self.ensure_one()

        if self.state == 'cancelled':
            raise ValidationError("Already cancelled.")

        self.state = 'cancelled'

    def action_reset_draft(self):
        self.state = 'draft'