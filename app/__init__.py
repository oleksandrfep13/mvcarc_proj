from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.Config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from app.models import airport, flight, payment, ticket, user

    from app.controllers.main_controller import main_bp
    from app.controllers.auth_controller import auth_bp
    from app.controllers.flight_controller import flight_bp
    from app.controllers.ticket_controller import ticket_bp
    from app.controllers.payment_controller import payment_bp
    from app.controllers.profile_controller import profile_bp
    from app.controllers.admin_controller import admin_bp
    from app.extensions import mail

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(flight_bp)
    app.register_blueprint(ticket_bp)
    app.register_blueprint(payment_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(admin_bp)
    mail.init_app(app)

    return app