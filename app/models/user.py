from app import db

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True)
    password_hash = db.Column(db.Text)
    role = db.Column(db.String(20), default="user")
    is_verified = db.Column(db.Boolean, default=False)