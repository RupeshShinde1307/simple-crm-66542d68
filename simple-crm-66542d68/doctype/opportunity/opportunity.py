### Python Controller (`opportunity.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import flt, today

class Opportunity(Document):
    def validate(self):
        self.validate_value()
        self.validate_closing_date()

    def validate_value(self):
        if self.value <= 0:
            frappe.throw("The opportunity value must be greater than zero.")

    def validate_closing_date(self):
        if self.closing_date and self.closing_date < today():
            frappe.throw("The expected closing date cannot be in the past.")

    def on_update(self):
        self.update_lead_status()

    def update_lead_status(self):
        if self.lead:
            lead = frappe.get_doc("Lead", self.lead)
            if self.stage == "Closed Won":
                lead.status = "Converted"
            elif self.stage == "Closed Lost":
                lead.status = "Lost"
            lead.save(ignore_permissions=True)
```

### Client Script (`opportunity.js`)

```javascript
frappe.ui.form.on('Opportunity', {
    refresh: function(frm) {
        frm.add_custom_button(__('Create Quotation'), function() {
            frappe.new_doc('Quotation', {
                opportunity: frm.doc.name,
                party_name: frm.doc.lead
            });
        }, __('Create'));
    },
    stage: function(frm) {
        if (frm.doc.stage === 'Closed Won' || frm.doc.stage === 'Closed Lost') {
            frm.set_df_property('closing_date', 'reqd', 1);
        } else {
            frm.set_df_property('closing_date', 'reqd', 0);
        }
    }
});
```

### Server Script (Optional: `opportunity_server_script.py`)

If you need a server script for additional logic, such as scheduled tasks or complex business logic, you can create a server script. Here's an example of a server script that could be used to send a reminder email if the opportunity is nearing its closing date:

```python
import frappe
from frappe.utils import add_days, today

def send_closing_reminder():
    opportunities = frappe.get_all('Opportunity', filters={
        'closing_date': ['<=', add_days(today(), 7)],
        'stage': ['!=', 'Closed Won'],
        'stage': ['!=', 'Closed Lost']
    }, fields=['name', 'opportunity_name', 'lead', 'closing_date'])

    for opp in opportunities:
        lead = frappe.get_doc('Lead', opp.lead)
        if lead.email_id:
            frappe.sendmail(
                recipients=lead.email_id,
                subject=f"Reminder: Opportunity '{opp.opportunity_name}' Closing Soon",
                message=f"Dear {lead.lead_name},<br><br>Your opportunity '{opp.opportunity_name}' is scheduled to close on {opp.closing_date}. Please take necessary actions.<br><br>Best Regards,<br>Your CRM Team"
            )
```

To use this server script, you would typically set it up as a scheduled task in Frappe's scheduler.