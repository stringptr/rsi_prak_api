from collections.abc import Sequence
from sqlalchemy import select
from sqlalchemy.orm import Session, defer, selectinload
from app.repositories.base import BaseRepository
from app.models.users import User as UserModel
from app.models.blogs import Blog as BlogModel
import app.schemas.users as user_schema


class UserRepository(BaseRepository[UserModel]):
    def get_all_user(self, db: Session) -> Sequence[UserModel]:
        query = select(UserModel)
        result = db.execute(query).scalars().all()
        return result

    def get_all_user_blog(self, db: Session) -> Sequence[UserModel]:
        query = select(UserModel).options(selectinload(UserModel.blog))
        result = db.execute(query).scalars().all()
        return result

    def get_user(self, db: Session, *, id: int) -> UserModel:
        query = select(UserModel).where(UserModel.id == id)
        result = db.execute(query).scalar_one()
        return result

    def create_user(
        self, db: Session, *, user_in: user_schema.UserRegister
    ) -> UserModel:
        new_user = UserModel(nama=user_in.nama, nim=user_in.nim, kelas=user_in.kelas)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user


user_repo = UserRepository(UserModel)
