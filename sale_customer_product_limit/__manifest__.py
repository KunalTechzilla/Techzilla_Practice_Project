# -*- coding: utf-8 -*-
{
    'name': 'Sale Customer Product Limit',
    'version': '19.0.1.0.0',
    'summary': 'Restrict each customer to a maximum of 2 allowed products on sales orders',
    'author': 'Custom',
    'category': 'Sales',
    'depends': ['sale', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
