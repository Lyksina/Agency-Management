frappe.ui.form.on("Agency", {
    refresh(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button("Create Supplier", () => {
                frappe.call({
                    method: "task.agency_management.doctype.agency.agency.create_supplier",
                    args: {
                        agency_name: frm.doc.name
                    },
                    callback: function (r) {
                        frappe.msgprint("Supplier Created: " + r.message);
                        frm.reload_doc();
                    }
                });
            });
        }
    }
});