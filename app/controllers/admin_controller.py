from flask import Blueprint, render_template, request, redirect, session
from app import db
from app.models.flight import Flight
from app.models.ticket import Ticket

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.before_request
def check_admin():
    if session.get("role") != "admin":
        return "Forbidden", 403


@admin_bp.route("/flights")
def admin_flights():
    flights = Flight.query.all()
    return render_template("admin/flights.html", flights=flights)


@admin_bp.route("/tickets")
def admin_tickets():
    tickets = Ticket.query.all()
    return render_template("admin/tickets.html", tickets=tickets)

@admin_bp.route("/flights/create", methods=["GET", "POST"])
def create_flight():
    if request.method == "POST":
        flight = Flight(
            flight_number=request.form["flight_number"],
            airline=request.form["airline"],
            base_price=request.form["base_price"],
            departure_time=request.form["departure_time"],
            arrival_time=request.form["arrival_time"],
            departure_airport_id=request.form["departure_airport_id"],
            arrival_airport_id=request.form["arrival_airport_id"],
        )

        db.session.add(flight)
        db.session.commit()

        return redirect("/admin/flights")

    return render_template("admin/create_flight.html")

