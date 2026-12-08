
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError

from utils.security import verify_token
from models.user import User
from .database import SessionLocal


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/auth/login"
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    try:
        payload = verify_token(token)
        user_id = payload.get("sub")

        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        try:
            user_id = int(user_id)
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=401,
                detail="Invalid user ID in token"
            )

        current_user = db.query(User).filter(
            User.id == user_id,
            User.is_active == True
        ).first()

        if current_user is None:
            raise HTTPException(
                status_code=401,
                detail="User not found or inactive"
            )

        return current_user

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


__all__ = [
    "get_db",
    "get_current_user"
]
