{
    'name': 'Hospital',
    'version': '19.0.1.0.0',
    'category': 'Healthcare',
    'summary': 'Manage patients, doctors, diseases, and visits with payments',
    'author': 'Your Company',


    'depends': ['base', 'web', 'mail', 'website','hr'],

    'data': [
        'security/ir.model.access.csv',
        'wizard/add_payment_wizard_view.xml',
        'data/server_action.xml',
        'data/cron.xml',
        'report/patient_report_template.xml',
        'report/patient_report_action.xml',
        'report/report.xml',
        'report/report_purchase.xml',
        'views/patient_website.xml',
        'views/patient_views.xml',
        'views/doctor_views.xml',
        'views/disease_views.xml',
        'views/patient_visit_views.xml',
        'views/menus.xml'

    ],

    'installable': True,
    'application': True,
    'license': 'LGPL-3'
}