import frappe

def execute(filters=None):
    columns = [
        {"label": "Agency", "fieldname": "agency", "fieldtype": "Link", "options": "Agency", "width": 180},
        {"label": "Item", "fieldname": "item_code", "fieldtype": "Link", "options": "Item", "width": 180},
        {"label": "Min Order Qty", "fieldname": "min_order_qty", "fieldtype": "Int", "width": 120},
        {"label": "Lead Time (Days)", "fieldname": "lead_time_days", "fieldtype": "Int", "width": 140},
    ]

    data = frappe.db.sql("""
        SELECT 
            a.name AS agency,
            ai.item_code,
            ai.min_order_qty,
            ai.lead_time_days
        FROM `tabAgency` a
        INNER JOIN `tabAgency Item` ai ON ai.parent = a.name
        ORDER BY a.name
    """, as_dict=True)

    return columns, data