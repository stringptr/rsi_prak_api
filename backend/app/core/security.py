from typing import Any
from datetime import datetime, timedelta, UTC
from jose import jwt
from app.core.config import settings


def create_access_token(data: dict[str, Any]):
    to_encode = data.copy()
    expire = datetime.now(UTC) + timedelta(days=7)
    to_encode.update({"exp": int(expire.timestamp())})
    return jwt.encode(
        to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )
