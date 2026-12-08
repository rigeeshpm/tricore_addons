{
    "name": "Sale Cancel Reason",
    "version": "20.0.1.0.0",
    "author": "",
    "category": "Sale",
    "license": "AGPL-3",
    "complexity": "normal",
    "website": "",
    "depends": ["sale"],
    "data": [
        "data/sale_order_cancel_reason.xml",
        "security/ir.access.csv",
        "view/sale_view.xml",
        "wizard/sale_order_cancel_wizard_views.xml",
        "wizard/mass_cancel_orders_view.xml",
    ],
    "auto_install": False,
    "installable": True,
}
