# Copyright (c) 2026, Asmita Sutar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class CustomPackingSlip(Document):
	

	def validate(self):
		customer = frappe.db.get_value(
			"Delivery Note",
			{"name": self.delivery_note,"docstatus" : 1},
			"customer"
		)
		self.customer_name = customer
	
	# @frappe.whitelist()
	# def get_delivery_notes(self, delivery_note):
	# 	self.get_item_details()
	# 	return frappe.db.get_value(
	# 		"Delivery Note",
	# 		delivery_note,
	# 		"customer",
	# 		as_dict=True
	# 	)
	# def get_item_details(self):
	# 	delivery_note_items = frappe.db.get_all(
	# 		"Delivery Note Item",
	# 		filters={"parent": self.delivery_note},
	# 		fields=["item_code", "item_name", "qty"]
	# 	)

	# 	for item in delivery_note_items:
	# 		self.append("items", {
	# 			"item_code": item.item_code,
	# 			"item_name": item.item_name,
	# 			"quantity": item.qty
	# 		})

	# def before_save(self):
	# 	delivery_note = frappe.get_doc("Delivery Note", self.delivery_note)
	# 	frappe.msgprint(str(delivery_note))

	# def before_submit(self):
	# 	frappe.db.set_value("Delivery Note",self.delivery_note,"customer_name",self.customer_name)
	# 	frappe.msgprint(f"Customer Name Updated in delivery Note{self.delivery_note}")
		

	# def on_submit(self):
	# 	dox = frappe.new_doc("Duplicate Packing Slip")
	# 	dox.delivery_note = self.delivery_note,
	# 	dox.customer_name = self.customer_name,
	# 	dox.from_case_no = self.from_case_no
	# 	for item in self.items:
	# 		dox.append("items", {
	# 		"item_code": item.item_code,
	# 		"item_name": item.item_name,
	# 		"qty": item.qty
	# 	})
	# 	dox.insert()
		# dox.custom_packing_slip = self.name
		# dox.submit()
		# frappe.msgprint("Duplicate Packing Slip Created Successfully")


	
	import frappe

def execute(filters=None):
    if not filters:
        filters = {}

    columns = get_columns()
    data = get_data(filters)

    return columns, data


def get_columns():
    return [
        {
            "label": "Packing Slip",
            "fieldname": "name",
            "fieldtype": "Link",
            "options": "Custom Packing Slip",
            "width": 160
        },
        {
            "label": "Delivery Note",
            "fieldname": "delivery_note",
            "fieldtype": "Link",
            "options": "Delivery Note",
            "width": 150
        },
        {
            "label": "Customer Name",
            "fieldname": "customer_name",
            "fieldtype": "Data",
            "width": 200
        },
        {
            "label": "From Package No",
            "fieldname": "from_case_no",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "To Package No",
            "fieldname": "to_case_no",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "Net Weight",
            "fieldname": "net_weight_pkg",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Net Weight UOM",
            "fieldname": "net_weight_uom",
            "fieldtype": "Link",
            "options": "UOM",
            "width": 120
        },
        {
            "label": "Gross Weight",
            "fieldname": "gross_weight_pkg",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Gross Weight UOM",
            "fieldname": "gross_weight_uom",
            "fieldtype": "Link",
            "options": "UOM",
            "width": 120
        },
        {
            "label": "Status",
            "fieldname": "status",
            "fieldtype": "Data",
            "width": 100
        }
    ]


def get_data(filters):
    conditions = ""
    values = {}

    if filters.get("delivery_note"):
        conditions += " AND delivery_note = %(delivery_note)s"
        values["delivery_note"] = filters.get("delivery_note")

    if filters.get("from_date") and filters.get("to_date"):
        conditions += " AND creation BETWEEN %(from_date)s AND %(to_date)s"
        values["from_date"] = filters.get("from_date")
        values["to_date"] = filters.get("to_date")

    query = f"""
        SELECT
            name,
            delivery_note,
            customer_name,
            from_case_no,
            to_case_no,
            net_weight_pkg,
            net_weight_uom,
            gross_weight_pkg,
            gross_weight_uom,
            status
        FROM `tabCustom Packing Slip`
        WHERE docstatus < 2 {conditions}
        ORDER BY modified DESC
    """

    return frappe.db.sql(query, values, as_dict=True)
