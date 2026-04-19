from .notification_target import NotificationTarget
from services.push_service import PushService

class PushAdapter(NotificationTarget):
    """
    Adapter for the PushService.
    Translates the notify() interface into the send_push() interface.
    """
    def __init__(self):
        # The adapter wraps the adaptee
        self.push_service = PushService()
        
    def notify(self, user: dict, message: str) -> dict:
        # Extract specific data required by the Adaptee
        user_id = user.get("user_id", "unknown_user")
        
        # Call the adaptee's specific method
        result = self.push_service.send_push(user_id=user_id, payload=message)
        
        # Add meta field to show adapter usage
        result["adapter_used"] = "PushAdapter -> notify(user, message)"
        return result
