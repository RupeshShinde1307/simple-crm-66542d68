Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Lead".

### 1. Python Controller (`lead.py`)

```python
from frappe.model.document import Document

class Lead(Document):
    def before_save(self):
        # Example: Automatically set status to 'Open' if not set
        if not self.status:
            self.status = 'Open'
    
    def validate(self):
        # Example: Ensure lead name is not empty
        if not self.lead_name:
            frappe.throw(_("Lead Name is required"))
```

### 2. Client Script (`lead.js`)

```javascript
frappe.ui.form.on('Lead', {
    refresh: function(frm) {
        // Example: Add a custom button to convert lead
        if (frm.doc.status === 'Contacted') {
            frm.add_custom_button(__('Convert to Customer'), function() {
                frappe.msgprint(__('Lead converted to customer.'));
                frm.set_value('status', 'Converted');
                frm.save();
            });
        }
    },
    lead_name: function(frm) {
        // Example: Validate lead name length
        if (frm.doc.lead_name && frm.doc.lead_name.length < 3) {
            frappe.msgprint(__('Lead Name must be at least 3 characters long.'));
            frappe.validated = false;
        }
    }
});
```

### 3. Server Script (if requested)

If you need a server script for specific server-side logic, please specify the requirements. For example, if you want to automatically send an email when a lead is converted, you could use a server script like this:

```python
# Server Script: Lead Conversion Notification
# Trigger: After Save

if doc.status == 'Converted':
    frappe.sendmail(
        recipients=[doc.email],
        subject=_("Congratulations on converting a lead!"),
        message=_("Dear {0}, your lead has been successfully converted.").format(doc.lead_name)
    )
```

### Notes:
- The Python controller includes basic validation and a default status setting.
- The Client Script adds a custom button to convert a lead and validates the lead name length.
- The Server Script is an optional example for sending an email upon lead conversion. Adjust the logic as needed for your specific requirements.

Make sure to adjust the code to fit your specific business logic and requirements.