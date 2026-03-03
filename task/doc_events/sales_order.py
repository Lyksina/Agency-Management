import frappe

def apply_dynamic_discount(doc, method):

    total = doc.net_total or 0

    doc.apply_discount_on = "Net Total"

    if total <= 100:
        doc.additional_discount_percentage = 0
        doc.additional_discount_amount = 0
    elif total <= 500:
        doc.additional_discount_percentage = 20
    else:
        doc.additional_discount_percentage = 30
    doc.calculate_taxes_and_totals()