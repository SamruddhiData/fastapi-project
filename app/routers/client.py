from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/clients/")
def create_client(client: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return {"message": "Client created", "user": user}