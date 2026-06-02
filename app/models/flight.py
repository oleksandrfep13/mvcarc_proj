from app import db

class Flight(db.Model):
    __tablename__ = "flights"

    id = db.Column(db.Integer, primary_key=True)
    flight_number = db.Column(db.String(20))
    airline = db.Column(db.String(100))

    departure_airport_id = db.Column(
        db.Integer,
        db.ForeignKey("airports.id")   # 🔥 MUST match
    )

    arrival_airport_id = db.Column(
        db.Integer,
        db.ForeignKey("airports.id")   # 🔥 MUST match
    )

    departure_time = db.Column(db.DateTime)
    arrival_time = db.Column(db.DateTime)
    base_price = db.Column(db.Float)

    departure_airport = db.relationship(
        "Airport",
        foreign_keys=[departure_airport_id]
    )

    arrival_airport = db.relationship(
        "Airport",
        foreign_keys=[arrival_airport_id]
    )