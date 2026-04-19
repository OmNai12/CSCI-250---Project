from flask import Flask, render_template, request

# Import Adaptees (for "Without Adapter" mode)
from services.email_service import EmailService
from services.sms_service import SMSService
from services.push_service import PushService

# Import Adapters (for "With Adapter" mode)
from adapters.email_adapter import EmailAdapter
from adapters.sms_adapter import SMSAdapter
from adapters.push_adapter import PushAdapter

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send_notification():
    """
    Handles the form submission and branches logic based on the selected mode:
    'without_adapter' vs 'with_adapter'.
    """
    mode = request.form.get("mode")
    channel = request.form.get("channel")
    message = request.form.get("message")
    
    # Unified User Object constructed from form inputs
    user = {
        "email": request.form.get("email"),
        "phone": request.form.get("phone"),
        "user_id": request.form.get("user_id"),
        "subject": request.form.get("subject")
    }

    result = {}

    if mode == "without_adapter":
        # ---------------------------------------------------------
        # WITHOUT ADAPTER: TIGHTLY COUPLED CODE
        # We must manually check the channel and call different methods
        # with different parameters for each specific service.
        # This violates the Open/Closed Principle because adding a new
        # channel requires modifying this if-else chain.
        # ---------------------------------------------------------
        if channel == "email":
            service = EmailService()
            # Explicitly knowing about send_email(to, subject, body)
            result = service.send_email(
                to=user["email"], 
                subject=user["subject"], 
                body=message
            )
            result["explanation"] = "Direct call to EmailService.send_email(). The client code is tightly coupled."
            
        elif channel == "sms":
            service = SMSService()
            # Explicitly knowing about send_sms(number, message)
            result = service.send_sms(
                number=user["phone"], 
                message=message
            )
            result["explanation"] = "Direct call to SMSService.send_sms(). The client code is tightly coupled."
            
        elif channel == "push":
            service = PushService()
            # Explicitly knowing about send_push(user_id, payload)
            result = service.send_push(
                user_id=user["user_id"], 
                payload=message
            )
            result["explanation"] = "Direct call to PushService.send_push(). The client code is tightly coupled."

    elif mode == "with_adapter":
        # ---------------------------------------------------------
        # WITH ADAPTER: LOOSELY COUPLED CODE
        # The client relies ONLY on the NotificationTarget interface.
        # We instantiate the correct adapter, and then the method call
        # is always identically notify(user, message).
        # ---------------------------------------------------------
        adapter = None
        if channel == "email":
            adapter = EmailAdapter()
        elif channel == "sms":
            adapter = SMSAdapter()
        elif channel == "push":
            adapter = PushAdapter()

        if adapter:
            # The client only calls notify() - it doesn't care about the underlying service method names!
            result = adapter.notify(user=user, message=message)
            result["explanation"] = f"Called {adapter.__class__.__name__}.notify(user, message). The adapter translated this into the specific service call internally. Client is loosely coupled."

    return render_template("index.html", result=result, user=user, mode=mode, channel=channel)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
