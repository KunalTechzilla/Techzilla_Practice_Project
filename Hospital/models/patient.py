from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import float_is_zero


class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Patient'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    name = fields.Char(string='Patient Name', required=True, tracking=True)
    age = fields.Integer(string='Age', tracking=True)

    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender', tracking=True)

    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')

    doctor_id = fields.Many2one(
        'hospital.doctor',
        string='Primary Doctor',
        tracking=True
    )

    active = fields.Boolean(string='Active', default=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('pending_payment', 'Pending Payment'),
        ('inactive', 'Inactive')
    ], string='Status', default='draft', tracking=True)

    total_paid = fields.Float(string='Total Paid', default=0.0, tracking=True)

    total_fees = fields.Float(
        string='Total Fees',
        compute='_compute_total_fees',
        store=True,
        tracking=True
    )

    pending_amount = fields.Float(
        string='Pending Amount',
        compute='_compute_pending_amount',
        store=True,
        tracking=True
    )

    visit_count = fields.Integer(
        string='Visit Count',
        compute='_compute_visit_count',
        store=True
    )

    visit_ids = fields.One2many(
        'hospital.patient.visit',
        'patient_id',
        string='Visits'
    )



    @api.depends('visit_ids.final_amount')
    def _compute_total_fees(self):
        for patient in self:
            patient.total_fees = sum(patient.visit_ids.mapped('final_amount'))

    @api.depends('total_fees', 'total_paid')
    def _compute_pending_amount(self):
        for patient in self:
            patient.pending_amount = max(patient.total_fees - patient.total_paid, 0)

    @api.depends('visit_ids')
    def _compute_visit_count(self):
        for patient in self:
            patient.visit_count = len(patient.visit_ids)



    def action_open_visits(self):
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Visits',
            'res_model': 'hospital.patient.visit',


            'view_mode': 'calendar,list,form',


            'domain': [('patient_id', '=', self.id)],


            'context': {'default_patient_id': self.id},
        }



    @api.constrains('age')
    def _check_age(self):
        for rec in self:
            if rec.age < 0:
                raise ValidationError("Age cannot be negative")

    # ------------------------
    # ACTION METHODS
    # ------------------------

    def action_mark_active(self):
        for patient in self:
            if float_is_zero(patient.pending_amount, precision_rounding=0.01):
                patient.state = 'active'

    def action_mark_pending_payment(self):
        for patient in self:
            if float_is_zero(patient.pending_amount, precision_rounding=0.01):
                patient.state = 'active'
            else:
                patient.state = 'pending_payment'

    def action_open_website(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': f'/patient/{self.id}',
            'target': 'new',
        }

