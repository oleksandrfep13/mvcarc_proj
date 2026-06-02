import random

class VerificationService:

    @staticmethod
    def generate_code():

        return str(random.randint(100000, 999999))