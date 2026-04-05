from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError

from .database import SessionLocal
from . import models

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"

# 🔑 OAuth2 (Swagger ke liye)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ✅ DATABASE DEPENDENCY
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ CURRENT USER (BEST PRACTICE VERSION)
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db = Depends(get_db)   # 👈 IMPORTANT FIX
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user