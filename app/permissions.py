from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Role
from app.schemas import TokenData
from app.auth import SECRET_KEY, ALGORITHM
from app.crud import can_manage as can_manage_fn, get_user

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        if user_id is None:
            raise HTTPException(401, "Invalid token")
    except JWTError:
        raise HTTPException(401, "Invalid token")

    user = db.query(User).join(Role).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(401, "User not found")

    return user


def can_manage_user(
    target_user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    target = db.query(User).join(Role).filter(User.id == target_user_id).first()
    if not target:
        raise HTTPException(404, "User not found")

    if not can_manage_fn(current_user.role.role_level, target.role.role_level):
        raise HTTPException(403, "Not allowed")

    return target
