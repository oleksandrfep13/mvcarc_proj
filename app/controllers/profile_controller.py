from flask import Blueprint, render_template, session, redirect
from app.models.ticket import Ticket

profile_bp = Blueprint("profile", __name__)

@profile_bp.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect("/login")

    tickets = Ticket.query.filter_by(user_id=session["user_id"]).all()

    return render_template("profile.html", tickets=tickets)