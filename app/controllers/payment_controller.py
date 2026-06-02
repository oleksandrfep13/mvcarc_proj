from flask import Blueprint, redirect, session
from app import db
from app.models.payment import Payment
from app.models.ticket import Ticket

payment_bp = Blueprint("payment", __name__)


@payment_bp.route("/pay/<int:ticket_id>")
def pay(ticket_id):

    if "user_id" not in session:
        return redirect("/login")

    ticket = Ticket.query.get(ticket_id)

    if ticket.status == "paid":
        return redirect("/profile")

    payment = Payment(
        ticket_id=ticket.id,
        amount=ticket.price,
        payment_method="card",
        status="success"
    )

    ticket.status = "paid"

    db.session.add(payment)
    db.session.commit()

    return redirect("/profile")