# MAL - Muchas responsabilidades
class UserManager:
    def validate_user(self, user): pass
    def save_user(self, user): pass
    def send_email(self, user): pass

# BIEN - Responsabilidades separadas
class UserValidator:
    def validate(self, user): 
        print("Validando usuario")

class UserRepository:
    def save(self, user):
        print("Guardando usuario en BD")

class EmailService:
    def send_welcome(self, user):
        print("Enviando email de bienvenida")