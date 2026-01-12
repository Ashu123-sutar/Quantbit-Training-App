// Copyright (c) 2026, Asmita Sutar and contributors
// For license information, please see license.txt


frappe.query_reports["Custom Packing Slip Script Report"] = {
    filters: [
        {
            fieldname: "delivery_note",
            label: "Delivery Note",
            fieldtype: "Link",
            options: "Delivery Note"
        },
        {
            fieldname: "from_date",
            label: "From Date",
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: "To Date",
            fieldtype: "Date"
        }
    ]
};
