### Python Controller (`contact.py`)

```python
from frappe.model.document import Document
import frappe
from frappe import _

class Contact(Document):
    def validate(self):
        self.validate_email()
        self.validate_phone_number()

    def validate_email(self):
        if self.email and not frappe.utils.validate_email_address(self.email):
            frappe.throw(_("Please enter a valid email address."))

    def validate_phone_number(self):
        if self.phone and not self.phone.isdigit():
            frappe.throw(_("Phone Number should only contain digits."))

    def before_save(self):
        self.full_name = f"{self.first_name} {self.last_name}".strip()

    def on_trash(self):
        frappe.msgprint(_("Contact {0} has been deleted.").format(self.full_name))
```

### Client Script (`contact.js`)

```javascript
frappe.ui.form.on('Contact', {
    refresh: function(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button(__('Send Email'), function() {
                frappe.prompt({
                    label: 'Message',
                    fieldname: 'message',
                    fieldtype: 'Text',
                    reqd: 1
                }, function(values) {
                    frappe.call({
                        method: 'simple_crm_66542d68.contacts.doctype.contact.contact.send_email',
                        args: {
                            contact_name: frm.doc.name,
                            message: values.message
                        },
                        callback: function(response) {
                            if (response.message) {
                                frappe.msgprint(__('Email sent successfully.'));
                            }
                        }
                    });
                }, __('Send Email'), __('Send'));
            });
        }
    }
});
```

### Server Script (Optional: `contact.py`)

If you want to include a server-side method for sending emails, you can add the following function to your Python controller:

```python
@frappe.whitelist()
def send_email(contact_name, message):
    contact = frappe.get_doc('Contact', contact_name)
    if not contact.email:
        frappe.throw(_("Contact does not have an email address."))

    frappe.sendmail(
        recipients=[contact.email],
        subject=_("Message from {0}").format(frappe.session.user),
        message=message
    )
    return True
```

### Explanation

1. **Python Controller (`contact.py`)**:
   - **Validation**: Ensures that the email is valid and the phone number contains only digits.
   - **Before Save**: Concatenates `first_name` and `last_name` to create a `full_name`.
   - **On Trash**: Displays a message when a contact is deleted.

2. **Client Script (`contact.js`)**:
   - **Refresh Event**: Adds a custom button to send an email to the contact. Prompts the user for a message and calls a server-side method to send the email.

3. **Server Script**:
   - **Send Email**: A whitelisted method that sends an email to the contact's email address using Frappe's `sendmail` function.