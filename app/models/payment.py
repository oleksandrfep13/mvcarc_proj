from app import db

class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)

    ticket_id = db.Column(db.Integer, db.ForeignKey("tickets.id"))
    amount = db.Column(db.Numeric(10,2))

    payment_method = db.Column(db.String(50))
    status = db.Column(db.String(20), default="pending")