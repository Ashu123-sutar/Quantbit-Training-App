# Copyright (c) 2026, Asmita Sutar and contributors
# For license information, please see license.txt

# import frappe

import frappe

def execute(filters=None):
    filters = filters or {}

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
            "label": "Doc Status",
            "fieldname": "docstatus",
            "fieldtype": "Int",
            "width": 100
        }
    ]


def get_data(filters):
    conditions = []
    values = {}

    if filters.get("delivery_note"):
        conditions.append("delivery_note = %(delivery_note)s")
        values["delivery_note"] = filters["delivery_note"]

    if filters.get("from_date"):
        conditions.append("creation >= %(from_date)s")
        values["from_date"] = filters["from_date"]

    if filters.get("to_date"):
        conditions.append("creation <= %(to_date)s")
        values["to_date"] = filters["to_date"]

    where_clause = " AND ".join(conditions)
    if where_clause:
        where_clause = "AND " + where_clause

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
            docstatus
        FROM `tabCustom Packing Slip`
        WHERE docstatus < 2
        {where_clause}
        ORDER BY modified DESC
    """

    return frappe.db.sql(query, values, as_dict=True)
