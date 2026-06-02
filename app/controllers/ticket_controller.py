from flask import Blueprint, render_template, request, redirect, session
from app import db
from app.models.ticket import Ticket
from app.models.flight import Flight
from datetime import datetime

ticket_bp = Blueprint("ticket", __name__)

@ticket_bp.route("/book/<int:flight_id>", methods=["GET", "POST"])
def book_ticket(flight_id):

    if "user_id" not in session:
        return redirect("/login")

    flight = Flight.query.get(flight_id)

    if flight.departure_time < datetime.utcnow():
        return "Booking closed: flight already departed", 400

    if request.method == "POST":
        seats = request.form.getlist("seats")

        existing = Ticket.query.filter_by(flight_id=flight_id).all()
        taken_seats = {t.seat_number for t in existing}

        for seat in seats:
            if seat in taken_seats:
                return f"Seat {seat} already taken", 400

        # створюємо кілька квитків
        for seat in seats:
            ticket = Ticket(
                user_id=session["user_id"],
                flight_id=flight.id,
                seat_number=seat,
                status="booked"
            )
            db.session.add(ticket)

        db.session.commit()

        return redirect("/profile")

    return render_template("book_ticket.html", flight=flight)

@ticket_bp.route("/ticket/pay/<int:ticket_id>", methods=["POST"])
def pay_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)

    if ticket.user_id != session["user_id"]:
        return "Forbidden", 403

    ticket.status = "paid"
    db.session.commit()

    return redirect("/profile")

@ticket_bp.route("/ticket/cancel/<int:ticket_id>", methods=["POST"])
def cancel_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)

    if ticket.user_id != session["user_id"]:
        return "Forbidden", 403

    db.session.delete(ticket)
    db.session.commit()

    return redirect("/profile")