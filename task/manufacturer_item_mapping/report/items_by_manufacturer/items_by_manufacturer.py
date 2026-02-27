import frappe

def execute(filters=None):
    columns = [
        {"label": "Manufacturer", "fieldname": "manufacturer", "fieldtype": "Link", "options": "Custom Manufacturer", "width": 180},
        {"label": "Item", "fieldname": "item_code", "fieldtype": "Link", "options": "Item", "width": 180},
        {"label": "Part Number", "fieldname": "part_number", "fieldtype": "Data", "width": 150},
        {"label": "GTIN", "fieldname": "gtin", "fieldtype": "Data", "width": 150},
    ]

    data = frappe.db.sql("""
        SELECT
            manufacturer,
            item_code,
            part_number,
            gtin
        FROM `tabManufacturer Item`
        ORDER BY manufacturer, item_code
    """, as_dict=True)

    return columns, data