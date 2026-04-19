from .notification_target import NotificationTarget
from services.sms_service import SMSService

class SMSAdapter(NotificationTarget):
    """
    Adapter for the SMSService.
    Translates the notify() interface into the send_sms() interface.
    """
    def __init__(self):
        # The adapter wraps the adaptee
        self.sms_service = SMSService()
        
    def notify(self, user: dict, message: str) -> dict:
        # Extract specific data required by the Adaptee
        number = user.get("phone", "0000000000")
        
        # Call the adaptee's specific method
        result = self.sms_service.send_sms(number=number, message=message)
        
        # Add meta field to show adapter usage
        result["adapter_used"] = "SMSAdapter -> notify(user, message)"
        return result
