# Copyright (c) 2026, Asmita Sutar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class TrainingDocType(Document):
	def before_save(self):
		if(self.status == 'completed'):
			frappe.msgprint('your form is successfully complete')
		else:
			frappe.msgprint('your form is not successfully completed')

	

		

	def before_submit(self):
		current_doc = frappe.get_doc('Training DocType', self.name)
		frappe.msgprint(str(current_doc))
	
		
		new_doc = frappe.new_doc('Training DocType')
		new_doc.traning_name = 'Task'
		new_doc.insert(ignore_permissions = True)
		frappe.msgprint(f"new document created : {new_doc.name}")
		

#	def validate(self):
#		self.get_value()
#
#	def get_value(self):
#		marks, status = frappe.db.get_value('Training DocType','pending00009',['marks','status'])
#		frappe.msgprint(("The parent marks is {0} and status is {1}").format(marks,status))

#	def on_update(self):
#		frappe.msgprint('Document Saved Successfully')
	
#	def before_insert(self):
#		frappe.msgprint('before insert executed')
#		self.status = "pending"
	
#	def before_naming(self):
#		frappe.msgprint("before naming executed")
	
#	#def autoname(self):
#		#self.name = "Task001"
	
#	def after_insert(self):
#		frappe.msgprint("after insert executed")
	

		
	



