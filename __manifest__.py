# -*- coding: utf-8 -*-
{
    'name': 'VG Payment PayU Provider',
    'version': '17.0.0.0.1',
    'category': 'Accounting/Payment Providers',
    'sequence': 1,
    'summary': 'PayU Payment Provider addon enables merchants to accept PayU hosted checkout payments with all methods, providing secure and flexible payment and finance solutions.',
    'description': "This module provides the integration of PayU as a payment provider in Odoo.",
    'icon': '/vg_payment_payu/static/description/icon.png',
    'author': 'Vishnu B',
    'website': 'http://vinu.unaux.com/',
    'depends': ['payment','sale'],
    'data': [
        'views/vg_payment_payu_templates.xml',
        'views/payment_provider_views.xml',
        'data/payment_provider_data.xml',
        'security/ir.model.access.csv',
        'data/ir_cron_payment_transaction.xml'
    ],
    'test': ['tests/test_payment_provider.py',
             'tests/test_payment_transaction.py'],
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'license': 'LGPL-3',
}