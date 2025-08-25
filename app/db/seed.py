from app.db.session import engine, SessionLocal
from app.models.patient import Patient
from app.models.observation import Observation
from sqlalchemy.orm import Session

# Create tables if not exist
from app.db.base import Base
Base.metadata.create_all(bind=engine)

def seed():
    db: Session = SessionLocal()
    # Seed Patients
    if not db.query(Patient).first():
        db.add_all([
            Patient(name="John Doe"),
            Patient(name="Jane Smith"),
        ])
    # Seed Observations
    if not db.query(Observation).first():
        db.add_all([
            Observation(value="Blood Pressure: 120/80"),
            Observation(value="Temperature: 37.0C"),
        ])
    db.commit()
    db.close()

if __name__ == "__main__":
    seed()
