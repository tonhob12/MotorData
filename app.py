from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///motorsData.db"

db = SQLAlchemy(app)

class Motor(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    force: Mapped[int] = mapped_column()

@app.route("/")
def bestMotor():
    mass = request.args.get("mass", type=int)
    motor = None
    if mass is not None:
        # Busca o motor com força >= massa, com a força necessária, sem extrapolar.
        motor = Motor.query.filter(Motor.force >= mass).order_by(Motor.force.asc()).first()
    return render_template("index.html", motor=motor)

with app.app_context():
    db.create_all()
    motores = [
        ("775pro", 350),
        ("RS-550", 250),
        ("RS-775", 400),
        ("NEO Brushless", 700),
        ("Falcon 500", 800),
        ("Redline Motor", 400),
        ("Mini CIM", 650),
        ("CIM Motor", 850),
        ("N20", 20),
        ("Servo MG996R", 100),
    ]

    for name, force in motores:
        if not Motor.query.filter_by(name=name).first():
            db.session.add(Motor(name=name, force=force))
    db.session.commit()

