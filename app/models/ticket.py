from app import db

class Ticket(db.Model):
    __tablename__ = "tickets"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    flight_id = db.Column(db.Integer, db.ForeignKey("flights.id"))

    seat_number = db.Column(db.String(10))
    status = db.Column(db.String(20), default="booked")

    user = db.relationship("User")
    flight = db.relationship("Flight")