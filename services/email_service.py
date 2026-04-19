class EmailService:
    """
    Adaptee 1: Existing third-party Email Service.
    Its interface uses: send_email(to, subject, body)
    """
    def send_email(self, to: str, subject: str, body: str) -> dict:
        print(f"[EmailService] Sending email to: {to}")
        print(f"[EmailService] Subject: {subject}")
        print(f"[EmailService] Body: {body}")
        
        # Simulating successful email dispatch
        return {
            "status": "success",
            "channel": "email",
            "internal_call": f"send_email(to='{to}', subject='{subject}', body='{body}')",
            "details": f"Email sent successfully to {to}"
        }
