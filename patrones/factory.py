class EmailNotification:
    def send(self, message):
        return f"Email: {message}"

class SMSNotification:
    def send(self, message):
        return f"SMS: {message}"

class NotificationFactory:
    def create_notification(self, type):
        if type == "email":
            return EmailNotification()
        elif type == "sms":
            return SMSNotification()
        else:
            raise ValueError("Tipo desconocido")

# Uso
factory = NotificationFactory()
email = factory.create_notification("email")
print(email.send("Hola mundo"))