# Notification System - Adapter Design Pattern Demo

This mini-project is a comprehensive, educational demonstration of the **Adapter Design Pattern** built using Python Flask, HTML, CSS, and JavaScript.

## 📌 Problem Statement & Real-World Use Case

Imagine you are building a web application that needs to notify users about events (e.g., successful registration, password resets). You want to support multiple channels: **Email**, **SMS**, and **Push Notifications**.

You decide to integrate three different third-party libraries (SDKs) to handle the actual sending. However, each library was developed by a different company and has a completely different method signature:

1. `EmailService` uses `send_email(to, subject, body)`
2. `SMSService` uses `send_sms(number, message)`
3. `PushService` uses `send_push(user_id, payload)`

### The Problem Before Adapter (Tightly Coupled)
If you don't use an adapter, your application code (the Client) has to manually check which notification type to send and then format the data specifically for that service's method. 
*   **Violates Open/Closed Principle:** If you add WhatsApp tomorrow, you have to find the `if-else` block and add a new condition.
*   **High Complexity:** The client needs to know the specific parameter names for every service.

### The Solution With Adapter (Loosely Coupled)
The Adapter Design Pattern acts as a bridge. We create a common `NotificationTarget` interface with a single method: `notify(user, message)`. We then write an "Adapter" for each service. The client just calls `notify()`, and the adapter internally translates it to `send_email()`, `send_sms()`, or `send_push()`.

## 🛠 Project Structure Explained

```text
├── app.py                         # Flask backend, handles routes and UI logic
├── requirements.txt               # Python dependencies
├── services/                      # The ADAPTEES (Third-party services)
│   ├── email_service.py           # send_email(to, subject, body)
│   ├── sms_service.py             # send_sms(number, message)
│   └── push_service.py            # send_push(user_id, payload)
├── adapters/                      # The ADAPTERS (The Solution)
│   ├── notification_target.py     # Target Interface: notify(user, message)
│   ├── email_adapter.py           # Translates notify() -> send_email()
│   ├── sms_adapter.py             # Translates notify() -> send_sms()
│   └── push_adapter.py            # Translates notify() -> send_push()
├── static/                        # Frontend assets
│   ├── css/style.css              # Vanilla CSS for styling
│   └── js/script.js               # Vanilla JS for dynamic form fields
└── templates/                     # Jinja2 HTML Templates
    ├── base.html                  # Layout wrapper
    └── index.html                 # Main interface
```

## 📊 Comparison Table

| Aspect | Without Adapter (Bad Design) | With Adapter (Good Design) |
| :--- | :--- | :--- |
| **Coupling** | Tightly coupled. Client knows all service methods. | Loosely coupled. Client only knows `NotificationTarget`. |
| **Extensibility** | Hard. Requires modifying client `if/else` statements. | Easy. Just create a new Adapter class. Client code doesn't change. |
| **Readability** | Poor. Cluttered with conditional logic. | Excellent. Clean, polymorphic calls. |
| **Maintenance** | High cost. | Low cost. |
| **Testing** | Harder to mock individual services in client. | Easy. Just mock the `NotificationTarget` interface. |

## 📐 UML Diagrams

### 1. Mermaid Diagram

```mermaid
classDiagram
    class Client {
        +send_notification(mode, channel, user, message)
    }

    class NotificationTarget {
        <<interface>>
        +notify(user: dict, message: str)
    }

    class EmailAdapter {
        -email_service: EmailService
        +notify(user, message)
    }

    class SMSAdapter {
        -sms_service: SMSService
        +notify(user, message)
    }

    class PushAdapter {
        -push_service: PushService
        +notify(user, message)
    }

    class EmailService {
        <<Adaptee>>
        +send_email(to, subject, body)
    }

    class SMSService {
        <<Adaptee>>
        +send_sms(number, message)
    }

    class PushService {
        <<Adaptee>>
        +send_push(user_id, payload)
    }

    Client --> NotificationTarget : Uses
    NotificationTarget <|-- EmailAdapter : Implements
    NotificationTarget <|-- SMSAdapter : Implements
    NotificationTarget <|-- PushAdapter : Implements
    
    EmailAdapter --> EmailService : Adapts
    SMSAdapter --> SMSService : Adapts
    PushAdapter --> PushService : Adapts
```

### 2. ASCII Diagram

```text
+----------------+          +-------------------------+
|     Client     | -------->| <<NotificationTarget>>  | (Target Interface)
|   (app.py)     |   Uses   | + notify(user, message) |
+----------------+          +-------------------------+
                                        ^
                                        | (Implements)
              +-------------------------+-------------------------+
              |                         |                         |
+-------------------------+ +-------------------------+ +-------------------------+
|      EmailAdapter       | |       SMSAdapter        | |       PushAdapter       |
|-------------------------| |-------------------------| |-------------------------|
| + notify(user, message) | | + notify(user, message) | | + notify(user, message) |
+-------------------------+ +-------------------------+ +-------------------------+
              |                         |                         |
              | (Wraps)                 | (Wraps)                 | (Wraps)
              v                         v                         v
+-------------------------+ +-------------------------+ +-------------------------+
|      EmailService       | |       SMSService        | |       PushService       |
|       (Adaptee)         | |       (Adaptee)         | |       (Adaptee)         |
|-------------------------| |-------------------------| |-------------------------|
| + send_email(...)       | | + send_sms(...)         | | + send_push(...)        |
+-------------------------+ +-------------------------+ +-------------------------+
```

## 🚀 Sequence & Flow

### Scenario 1: Without Adapter (Tight Coupling)
1. User submits form for `Email` with Mode: `Without Adapter`.
2. `app.py` receives POST request.
3. Code enters `if mode == "without_adapter"`.
4. Code evaluates `if channel == "email"`.
5. Code instantiates `EmailService()`.
6. Code manually extracts `email` and `subject` from the request.
7. Code explicitly calls `send_email(to=user['email'], subject=user['subject'], body=message)`.

### Scenario 2: With Adapter (Loose Coupling)
1. User submits form for `Email` with Mode: `With Adapter`.
2. `app.py` receives POST request.
3. Code enters `elif mode == "with_adapter"`.
4. A factory or mapping selects `EmailAdapter()`.
5. Code calls the *interface method*: `adapter.notify(user=user, message=message)`.
6. Inside `EmailAdapter`, it extracts what it needs and calls `send_email()`. 
7. **Benefit:** The `app.py` route does not care what `send_email()` looks like. It only cares about `notify()`.

## 👨‍🏫 Interview / Viva Presentation Guide

**How to explain this project in an interview (1-minute pitch):**
> "For my project, I built a Notification System to demonstrate the Adapter Design Pattern. The problem was that we had three different services (Email, SMS, Push) with completely incompatible methods like `send_email` vs `send_sms`. I created a common interface called `NotificationTarget` with a unified `notify()` method. I then created Adapters for each service. This decoupled the client code from the specific third-party implementations, strictly adhering to the Open/Closed Principle."

**Key Terms to Mention:**
*   **Target Interface:** The common interface the client expects (`NotificationTarget`).
*   **Adaptee:** The incompatible legacy/third-party class (`EmailService`).
*   **Adapter:** The wrapper class that maps the Target Interface to the Adaptee (`EmailAdapter`).
*   **Loose Coupling:** The client no longer depends on concrete third-party classes directly.
*   **Open/Closed Principle:** The system is open for extension (add new adapters easily) but closed for modification (don't need to change client code).

**Common Interview Question:** *"What if we need to add WhatsApp notifications?"*
> **Answer:** "With the Adapter pattern, it's trivial. We just create a `WhatsAppService` (Adaptee) and a `WhatsAppAdapter` that implements `NotificationTarget`. The client code (the core app) remains completely untouched, except for perhaps a factory registration."

## 💻 Setup and Running Instructions

1. **Ensure you have a virtual environment setup.** (You've already done this via `.venv`).
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Flask application:**
   ```bash
   python app.py
   ```
4. **Open in Browser:**
   Navigate to `http://127.0.0.1:5000`

## 📸 Screenshots & Sample Output
*(Placeholder - once you run the app, you will see the beautifully styled frontend. When you submit a request, the right panel will dynamically show the exact Internal Method Executed vs the Adapter Interface Called).*

**Sample Output Data:**
```json
{
  "status": "success",
  "channel": "email",
  "internal_call": "send_email(to='alice@example.com', subject='Welcome', body='Hello')",
  "adapter_used": "EmailAdapter -> notify(user, message)",
  "details": "Email sent successfully to alice@example.com",
  "explanation": "Called EmailAdapter.notify(user, message). The adapter translated this into the specific service call internally."
}
```

## 🔮 Future Improvements
*   **Factory Pattern Integration:** Currently, `app.py` instantiates the Adapters manually. A `NotificationFactory` could be introduced to further decouple object creation.
*   **Dependency Injection:** Injecting the specific adapters into a Service Layer rather than directly in the Flask Route.
*   **Database Logging:** Log the `results` dictionary to a SQLite database for audit trails.
