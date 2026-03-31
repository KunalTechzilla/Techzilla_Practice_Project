{
    'name': 'Customer Product Access Control',
    'version': '1.0',
    'summary': 'Restrict which products a customer is approved to order',
    'description': """
        Adds a product access control system to res.partner.
        When activated on a customer, only approved products can be
        added to their sale orders. Validation fires on onchange,
        constrains, and order confirmation.
    """,
    'category': 'Sales',
    'depends': ['sale_management', 'contacts'],
    'author': 'Teckzilla',
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_view.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
