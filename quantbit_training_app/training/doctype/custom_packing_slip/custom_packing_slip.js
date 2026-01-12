// // Copyright (c) 2026, Asmita Sutar and contributors
// // For license information, please see license.txt

// // frappe.ui.form.on("Custom Packing Slip", {
// // 	refresh(frm) {

// // 	},
// // });


// frappe.ui.form.on('Custom Packing Slip', {
//     onload(frm) {
//         frm.set_query('delivery_note', function() {
//             return {
//                 filters: {
//                     docstatus: 1  
//                 }
//             };
//         });
//     },

//     setup(frm) {
// 		frm.set_query("delivery_note", () =>({
// 			filters: { docstatus: 1 }
// 		}));
// 		frm.set_query('item_code', 'items', function() {
// 			return {
// 				'filters': {
// 					'is_stock_item': 1
// 				}
// 			};
// 		});
// 	},

//     delivery_note(frm) {
//         if (!frm.doc.delivery_note) {
// 			frm.set_value("customer_name", "");
// 			return;
// 		}

// 	    frappe.call({
// 	    method: "get_delivery_notes",
// 	    doc: frm.doc,
// 	    args: {
// 		    delivery_note: frm.doc.delivery_note
// 	    },
// 	    callback: function (response) {
// 		    if (response.message) {
// 			    frm.set_value("customer_name", response.message.customer);
// 		    }
// 	    }
//     });
// }
// });

frappe.query_reports["Custom Packing Slip Report"] = {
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




	


    