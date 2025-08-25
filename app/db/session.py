from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Use localhost for local development, db for Docker
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://fhir:fhirpass@localhost:5432/fhirdb")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
