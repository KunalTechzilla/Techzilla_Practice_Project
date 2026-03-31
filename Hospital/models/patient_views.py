from odoo import api, fields, models
from odoo.exceptions import ValidationError
from datetime import timedelta



class HospitalPatientVisit(models.Model):
    _name = 'hospital.patient.visit'
    _description = 'Patient Visit'
    _rec_name = 'name'
    _order = 'date desc'


    name = fields.Char(
        string="Reference",
        compute="_compute_name",
        store=True
    )


    date = fields.Datetime(
        string='Visit Date',
        required=True,
        default=fields.Datetime.now
    )

    patient_id = fields.Many2one('hospital.patient', required=True)
    doctor_id = fields.Many2one('hospital.doctor', required=True)
    disease_id = fields.Many2one('hospital.disease', required=True)

    consultation_fee = fields.Float(
        compute='_compute_consultation_fee',
        store=True
    )

    discount = fields.Float(
        compute='_compute_discount',
        store=True
    )

    final_amount = fields.Float(
        compute='_compute_final_amount',
        store=True
    )



    @api.depends('patient_id', 'date')
    def _compute_name(self):
        for rec in self:
            if rec.patient_id and rec.date:
                rec.name = f"{rec.patient_id.name} - {rec.date}"
            else:
                rec.name = "Visit"

    @api.depends('disease_id')
    def _compute_consultation_fee(self):
        for rec in self:
            rec.consultation_fee = rec.disease_id.consultation_fee or 0.0

    @api.depends('consultation_fee', 'patient_id')
    def _compute_discount(self):
        for rec in self:
            if rec.patient_id:
                visits = self.search([
                    ('patient_id', '=', rec.patient_id.id),
                    ('id', '!=', rec.id)
                ])
                rec.discount = rec.consultation_fee * 0.1 if visits else 0.0
            else:
                rec.discount = 0.0

    @api.depends('consultation_fee', 'discount')
    def _compute_final_amount(self):
        for rec in self:
            rec.final_amount = rec.consultation_fee - rec.discount



    @api.constrains('date')
    def _check_date(self):
        for rec in self:
            if rec.date:
                today = fields.Date.today()
                visit_date = rec.date.date()
                max_date = today + timedelta(days=30)

                if visit_date < today:
                    raise ValidationError("You cannot book appointments in the past.")


                if visit_date > max_date:
                    raise ValidationError("You can only book appointments within 30 days.")