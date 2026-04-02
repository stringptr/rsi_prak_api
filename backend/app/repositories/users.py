from sqlalchemy.orm import Session
from app.repositories.base import BaseRepository
from app.models.users import User as UserModel
import app.schemas.users as user_schema


class UserRepository(BaseRepository[UserModel]):
    def create_user(
        self, db: Session, *, user_in: user_schema.UserRegister
    ) -> UserModel:
        new_user = UserModel(nama=user_in.nama, nim=user_in.nim, kelas=user_in.kelas)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user


user_repo = UserRepository(UserModel)
