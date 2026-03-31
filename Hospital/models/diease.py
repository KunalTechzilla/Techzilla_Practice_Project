from odoo import fields, models
from odoo.exceptions import ValidationError


class HospitalDisease(models.Model):
    _name = 'hospital.disease'
    _description = 'Disease'
    _order = 'name'

    name = fields.Char(string='Disease Name', required=True, tracking=True)

    code = fields.Char(string='Code', tracking=True)

    consultation_fee = fields.Float(
        string='Consultation Fee',
        required=True,
        tracking=True
    )

    active = fields.Boolean(string='Active', default=True)



    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Disease code must be unique!'),
        ('fee_positive', 'CHECK(consultation_fee >= 0)', 'Consultation fee must be positive!')
    ]