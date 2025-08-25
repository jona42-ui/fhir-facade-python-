from sqlalchemy import Column, Integer, String
from app.db.base import Base

class Observation(Base):
    __tablename__ = "observations"
    id = Column(Integer, primary_key=True, index=True)
    value = Column(String)
