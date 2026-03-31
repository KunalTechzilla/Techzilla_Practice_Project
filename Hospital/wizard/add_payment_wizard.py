from odoo import models, fields, _
from odoo.exceptions import ValidationError

class AddPaymentWizard(models.TransientModel):
    _name = 'add.payment.wizard'
    _description = 'Add Payment Wizard'

    patient_id = fields.Many2one('hospital.patient', string="Patient", required=True)
    amount = fields.Float(string="Amount", required=True)

    def action_add_payment(self):
        self.ensure_one()
        patient = self.patient_id

        if self.amount <= 0:
            raise ValidationError(_("Amount must be positive"))


        new_total_paid = patient.total_paid + self.amount


        patient.write({
            'total_paid': new_total_paid
        })


        if patient.total_fees - new_total_paid == 0:
            patient.write({
                'state': 'active'
            })

        return {'type': 'ir.actions.act_window_close'}