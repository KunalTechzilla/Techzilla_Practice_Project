from odoo import http
from odoo.http import request


class HospitalController(http.Controller):

    @http.route('/patient/<int:patient_id>', type='http', auth='public', website=True)
    def patient_detail(self, patient_id, **kwargs):
        patient = request.env['hospital.patient'].sudo().browse(patient_id)

        return request.render('Hospital.patient_detail_page', {
            'patient': patient
        })