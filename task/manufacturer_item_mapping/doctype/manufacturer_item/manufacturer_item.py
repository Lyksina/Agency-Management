import frappe
from frappe.model.document import Document

class ManufacturerItem(Document):
    def validate(self):
        manufacturer = frappe.get_doc("Custom Manufacturer", self.manufacturer)
        if manufacturer.is_blocked:
            frappe.throw("This Manufacturer is blocked. You cannot add items to it.")
        if not self.part_number:
            self.part_number = self.item_code
        if frappe.db.exists("Manufacturer Item", {
            "manufacturer": self.manufacturer,
            "item_code": self.item_code,
            "name": ["!=", self.name]
        }):
            frappe.throw("This Manufacturer and Item combination already exists.")