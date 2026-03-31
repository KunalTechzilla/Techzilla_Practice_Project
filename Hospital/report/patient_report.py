from odoo import models

class PatientReport(models.AbstractModel):
    _name = 'report.hospital.report_patient_template'
    _description = 'Patient Report'

    def _get_report_values(self, docids, data=None):
        docs = self.env['hospital.patient'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'hospital.patient',
            'docs': docs,
        }