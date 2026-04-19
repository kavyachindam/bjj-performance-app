from sqlalchemy import Column, Integer, String, Float
from database import Base

class TrainingSession(Base):
    __tablename__ = "training_sessions"
    id = Column(Integer, primary_key=True)
    rounds = Column(Integer)
    round_minutes = Column(Integer)
    rpe = Column(Integer)
