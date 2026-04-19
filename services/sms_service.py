class SMSService:
    """
    Adaptee 2: Existing third-party SMS Service.
    Its interface uses: send_sms(number, message)
    """
    def send_sms(self, number: str, message: str) -> dict:
        print(f"[SMSService] Sending SMS to number: {number}")
        print(f"[SMSService] Message: {message}")
        
        # Simulating successful SMS dispatch
        return {
            "status": "success",
            "channel": "sms",
            "internal_call": f"send_sms(number='{number}', message='{message}')",
            "details": f"SMS sent successfully to {number}"
        }
