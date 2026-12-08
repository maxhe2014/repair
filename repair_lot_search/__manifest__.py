# -*- coding: utf-8 -*-
{
    "name": "Repair Order - Lot/SN Search",
    "version": "17.0.1.0.0",
    "category": "Repair",
    "summary": "Search repair orders by lot/serial number",
    "description": """
Repair Order - Lot/SN Search
============================

Adds the ability to search repair orders directly by the lot/serial number
of the product being repaired.

Features
--------
* Exposes ``lot_id`` (序列号) as a dedicated filterable field in the repair
  order search view.
* Extends the main search box so typing a lot/SN number matches repair
  orders (existing behaviour still matches repair order name and product).

Usage
-----
* Open Repair > Repair Orders.
* Use the "序列号" (Lot/SN) filter dropdown to pick a specific lot/SN.
* Or simply type the serial number in the search box; repair orders whose
  ``lot_id.name`` matches will appear.
    """,
    "author": "metaodoo.com",
    "license": "OPL-1",
    "depends": ["repair"],
    "data": [
        "views/repair_views.xml",
    ],
    "installable": True,
    "auto_install": False,
    "application": False,
}
