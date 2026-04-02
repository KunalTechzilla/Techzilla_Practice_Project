from odoo import models, fields, api
from odoo.exceptions import ValidationError


class MoviePaymentWizard(models.TransientModel):
    _name = 'movie.payment.wizard'
    _description = 'Payment Wizard'

    ticket_id = fields.Many2one(
        'movie.ticket',
        string='Ticket',
        required=True,
        readonly=True
    )
    payment_amount = fields.Float(
        string='Payment Amount',
        required=True
    )
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('card', 'Card')
    ], string='Payment Method', required=True, default='cash')


    @api.model
    def default_get(self, fields):
        res = super().default_get(fields)
        ticket_id = self.env.context.get('default_ticket_id')
        if ticket_id:
            ticket = self.env['movie.ticket'].browse(ticket_id)
            res['payment_amount'] = ticket.total_amount
        return res


    def action_confirm_payment(self):
        self.ensure_one()


        if self.ticket_id.state == 'paid':
            raise ValidationError("This ticket is already paid.")


        if self.payment_amount <= 0:
            raise ValidationError("Payment amount must be greater than 0.")

        if self.payment_amount != self.ticket_id.total_amount:
            raise ValidationError("Payment must match total amount.")


        self.ticket_id.action_confirm_payment(
            self.payment_amount,
            self.payment_method
        )

        return {'type': 'ir.actions.act_window_close'}