class EmailService:
    def send(self, to, message):
        print(f"Email a {to}: {message}")

class SMSService:
    def send(self, to, message):
        print(f"SMS a {to}: {message}")

class NotificationService:
    def __init__(self, service):  # Inyección por constructor
        self.service = service
    
    def notify(self, to, message):
        self.service.send(to, message)

# Uso
email_notifier = NotificationService(EmailService())
sms_notifier = NotificationService(SMSService())

email_notifier.notify("usuario@test.com", "Hola por email")
sms_notifier.notify("+123456789", "Hola por SMS")