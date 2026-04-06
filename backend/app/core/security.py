from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt
from typing import Any
from datetime import datetime, timedelta, UTC
from app.core.config import settings
from app.db.session import get_db
from app.repositories.users import user_repo


def create_access_token(data: dict[str, Any]):
    to_encode = data.copy()
    expire = datetime.now(UTC) + timedelta(days=7)
    to_encode.update({"exp": int(expire.timestamp())})
    return jwt.encode(
        to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/login")


def get_current_user(
    db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)
):
    try:
        payload = jwt.decode(
            token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
        sub = payload.get("sub")
        if sub is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        user_id: int = int(sub)
        return user_id
    except Exception:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
