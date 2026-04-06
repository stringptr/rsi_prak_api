from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
import app.services.users as user_service
import app.schemas.users as user_schema
from app.repositories.users import user_repo


router = APIRouter()


@router.post("/", response_model=user_schema.UserWithToken)
def register(
    user_in: user_schema.UserRegister,
    db: Session = Depends(get_db),
):
    res = user_service.register(db=db, user_in=user_in)
    return res


@router.get("/", response_model=list[user_schema.UserWithBlog])
def get(
    db: Session = Depends(get_db),
):
    res = user_repo.get_all_user_blog(db=db)
    return res
