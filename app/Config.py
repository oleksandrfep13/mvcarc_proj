class Config:

    SQLALCHEMY_DATABASE_URI = (
        "postgresql://postgres:14dfg890tt@localhost:5432/airtickets"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SECRET_KEY = "super-secret-key"

    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True

    MAIL_USERNAME = "alexandrshapovalov11@gmail.com"
    MAIL_PASSWORD = "ztce vqhi vtqn ljdf"