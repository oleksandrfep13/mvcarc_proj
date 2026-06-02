from app.services.validation_service import ValidationService
from app.services.verification_service import VerificationService
from app.services.email_service import EmailService


class RegistrationFacade:

    def __init__(self):

        self.validator = ValidationService()

        self.verifier = VerificationService()

        self.email_service = EmailService()

    def start_registration(self, email, password):

        if not self.validator.validate_email(email):
            return False, "Invalid email"

        if not self.validator.validate_password(password):
            return False, "Password too short"

        code = self.verifier.generate_code()

        self.email_service.send_code(email, code)

        return True, code