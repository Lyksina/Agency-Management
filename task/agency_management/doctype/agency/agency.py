import frappe
from frappe.model.document import Document

class Agency(Document):
    def validate(self):
        if not self.is_active:
            if self.agency_item:
                frappe.throw("Cannot deactivate Agency with linked items.")

@frappe.whitelist()
def create_supplier(agency_name):
    agency = frappe.get_doc("Agency", agency_name)

    # Optional safety: prevent duplicate supplier creation
    if agency.supplier:
        frappe.throw("Supplier already linked to this Agency.")

    supplier = frappe.new_doc("Supplier")
    supplier.supplier_name = agency.agency_name
    supplier.save(ignore_permissions=True)

    agency.supplier = supplier.name
    agency.save(ignore_permissions=True)

    return supplier.name