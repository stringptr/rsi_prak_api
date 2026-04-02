from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
import app.services.users as user_service
import app.schemas.users as user_schema


router = APIRouter()


@router.post("/", response_model=user_schema.UserWithToken)
def register(
    user_in: user_schema.UserRegister,
    db: Session = Depends(get_db),
):
    res = user_service.register(db=db, user_in=user_in)
    return res
