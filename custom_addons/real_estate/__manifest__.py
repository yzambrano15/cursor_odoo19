{
    'name': 'Real Estate in odoo',
    'version': '19.0.1.0.0',
    'summary': 'Bienes y raices',
    'author': 'Yusberlis Zambrano',
    'category': 'Custom/Real Estate',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/estate_property_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3'
}