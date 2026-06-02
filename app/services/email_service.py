from flask_mail import Message
from app.extensions import mail

class EmailService:

    @staticmethod
    def send_code(email, code):

        msg = Message(
            subject="Airtickets Verification",
            recipients=[email],
            sender = "alexandrshapovalov11@gmail.com"
        )

        msg.body = f"Your verification code: {code}"

        mail.send(msg)