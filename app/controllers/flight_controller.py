from flask import Blueprint, render_template, request
from app.models import Airport
from app.models.flight import Flight

flight_bp = Blueprint("flight", __name__)


@flight_bp.route("/flights")
def flights():

    destination = request.args.get("destination")

    query = Flight.query.join(Flight.arrival_airport)

    if destination:
        query = query.filter(
            Airport.city.ilike(f"%{destination}%")
        )

    flights = query.all()

    return render_template(
        "flights.html",
        flights=flights,
        destination=destination
    )