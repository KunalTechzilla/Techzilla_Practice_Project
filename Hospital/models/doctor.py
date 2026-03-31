from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HospitalDoctor(models.Model):
    _name = 'hospital.doctor'
    _description = 'Doctor'
    _order = 'name'

    name = fields.Char(string='Doctor Name', required=True, tracking=True)


    specialty = fields.Selection([
        ('general', 'General Physician'),
        ('cardio', 'Cardiologist'),
        ('neuro', 'Neurologist'),
        ('ortho', 'Orthopedic'),
        ('derma', 'Dermatologist'),
    ], string='Specialty', tracking=True)

    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')

    active = fields.Boolean(string='Active', default=True)


    @api.constrains('email')
    def _check_email(self):
        for rec in self:
            if rec.email and '@' not in rec.email:
                raise ValidationError("Please enter a valid email address.")