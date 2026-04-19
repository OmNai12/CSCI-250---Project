class PushService:
    """
    Adaptee 3: Existing third-party Push Notification Service.
    Its interface uses: send_push(user_id, payload)
    """
    def send_push(self, user_id: str, payload: str) -> dict:
        print(f"[PushService] Sending Push Notification to user: {user_id}")
        print(f"[PushService] Payload: {payload}")
        
        # Simulating successful Push dispatch
        return {
            "status": "success",
            "channel": "push",
            "internal_call": f"send_push(user_id='{user_id}', payload='{payload}')",
            "details": f"Push notification sent successfully to user {user_id}"
        }
