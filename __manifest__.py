# -*- coding: utf-8 -*-
{
    'name': 'POS Filter Sales Orders',
    'version': '16.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Dynamic filtering for Sales Orders in POS (Confirmed, To Invoice, All)',
    'description': """
POS Filter Sales Orders
=======================
This module enhances the UX of the "Quotation/Order" screen in the Point of Sale.

Key Features:
-------------
* **Dynamic Filtering:** Adds buttons in the POS interface to filter orders instantly.
* **Modes Supported:**
    * **All:** Standard Odoo behavior.
    * **Confirmed Only:** Hides Draft/Sent quotations, shows only Sales and Done orders.
    * **To Invoice:** (Best for Cashiers) Shows only orders ready to be paid/invoiced.
* **Default Configuration:** Set the default filter behavior from the backend settings.

Technical Notes:
----------------
* Extends `SaleOrderManagementControlPanel` using Owl.
* Reactive state management for instant filtering without reloading.
* Zero-dependency on `pos_session` model extension (Clean Architecture).
    """,
    'author': 'Marlon Macario',
    'website': 'https://github.com/MarlonMac',
    'depends': ['point_of_sale', 'pos_sale'],
    'data': [
        'views/res_config_settings_view.xml',
    ],
    'assets': {
        'point_of_sale.assets': [
            'pos_filter_orders/static/src/css/pos_filter.css',
            'pos_filter_orders/static/src/js/SaleOrderManagementControlPanel.js',
            'pos_filter_orders/static/src/xml/SaleOrderManagementControlPanel.xml',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}