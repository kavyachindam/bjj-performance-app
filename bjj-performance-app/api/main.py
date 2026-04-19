from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
from models import TrainingSession

app = FastAPI()
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "API Running"}

@app.post("/training")
def log_training(rounds: int, minutes: int, rpe: int, db: Session = Depends(get_db)):
    session = TrainingSession(rounds=rounds, round_minutes=minutes, rpe=rpe)
    db.add(session)
    db.commit()
    return {"status": "saved"}

@app.get("/load")
def training_load(db: Session = Depends(get_db)):
    sessions = db.query(TrainingSession).all()
    total = sum(s.rounds * s.round_minutes * s.rpe for s in sessions)
    return {"training_load": total}
