import re

class ValidationService:

    def validate_email(self, email):

        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

        return re.match(pattern, email)

    def validate_password(self, password):

        return len(password) >= 6