from .notification_target import NotificationTarget
from services.email_service import EmailService

class EmailAdapter(NotificationTarget):
    """
    Adapter for the EmailService.
    Translates the notify() interface into the send_email() interface.
    """
    def __init__(self):
        # The adapter wraps the adaptee
        self.email_service = EmailService()
        
    def notify(self, user: dict, message: str) -> dict:
        # Extract specific data required by the Adaptee
        # Here we extract 'email' and we can use a default subject or extract it if present
        to = user.get("email", "unknown@example.com")
        subject = user.get("subject", "Default Notification Subject")
        
        # Call the adaptee's specific method
        result = self.email_service.send_email(to=to, subject=subject, body=message)
        
        # We can add an extra meta field to show that the adapter was used
        result["adapter_used"] = "EmailAdapter -> notify(user, message)"
        return result
