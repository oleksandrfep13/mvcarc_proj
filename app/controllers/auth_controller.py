from flask import Blueprint, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from app.models.user import User
from app.facade.registration_facade import RegistrationFacade

auth_bp = Blueprint("auth", __name__)

# -------------------
# REGISTER
# -------------------
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:
            return "Email already registered"

        facade = RegistrationFacade()

        success, code = facade.start_registration(
            email,
            password
        )

        if not success:
            return code

        session["pending_name"] = name
        session["pending_email"] = email
        session["pending_password"] = password
        session["verification_code"] = code

        return redirect("/verify")

    return render_template("register.html")


@auth_bp.route("/verify", methods=["GET", "POST"])
def verify():

    if request.method == "POST":

        code = request.form["code"]

        if code != session.get("verification_code"):
            return "Invalid verification code"

        user = User(
            name=session["pending_name"],
            email=session["pending_email"],
            password_hash=generate_password_hash(
                session["pending_password"]
            ),
            is_verified=True
        )

        db.session.add(user)
        db.session.commit()

        session.pop("pending_name", None)
        session.pop("pending_email", None)
        session.pop("pending_password", None)
        session.pop("verification_code", None)

        return redirect("/login")

    return render_template("verify.html")


# -------------------
# LOGIN
# -------------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):
            session["user_id"] = user.id
            session["role"] = user.role
            return redirect("/flights")

        return "Invalid email or password"

    return render_template("login.html")


# -------------------
# LOGOUT
# -------------------
@auth_bp.route("/logout")
def logout():
    session.pop("user_id", None)
    return redirect("/login")