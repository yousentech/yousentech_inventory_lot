
{
    'name': 'yousentech_inventory_lot',
    'category': 'Inventory',
    'summary': """This module enhances inventory management by allowing the compute of serial numbers""",
    'description': """
        * Serial Numbers: Maintain accurate tracking of inventory items with lot or serial numbers.""",
    'author': 'yousen tech Techno Solutions, Odoo SA',
    'website': "https://www.qimamhd.com",
    'company': 'yousen Techno Solutions',
    'maintainer': 'yousen Techno Solutions',
    'depends': ['base', 'sale','account','stock',],
    'data': [
        'views/account_move_line.xml'],
   
    'images': ['static/description/icon.png'],

    'license': 'LGPL-3',
    'images': [],
    'sequence': '-100',
    'installable': True,
    'auto_install': False,
    'application': True,
}
