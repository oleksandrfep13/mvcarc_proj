from app import create_app, db
from app.models.user import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():

    existing = User.query.filter_by(email="admin@test.com").first()

    if not existing:
        admin = User(
            name="Admin",
            email="admin@test.com",
            password_hash=generate_password_hash("123456"),
            role="admin"
        )

        db.session.add(admin)
        db.session.commit()

        print("Admin created")
    else:
        print("Admin already exists")