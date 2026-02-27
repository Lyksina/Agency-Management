import frappe

@frappe.whitelist(allow_guest=True)
def get_manufacturers_by_item(item_code):
    return frappe.get_all(
        "Manufacturer Item",
        filters={"item_code": item_code},
        fields=["manufacturer", "part_number", "gtin"]
    )