from sqlalchemy.orm import Session
import app.schemas.users as user_schema
from app.repositories.users import user_repo
from app.core.security import create_access_token
import app.schemas.auths as auths


def register(db: Session, user_in: user_schema.UserRegister):
    user_model = user_repo.create_user(db=db, user_in=user_in)
    user = user_schema.UserBase.model_validate(user_model)

    token_data = {"sub": str(user_model.id)}
    access_token_str = create_access_token(data=token_data)
    access_token = auths.BearerToken(access_token=access_token_str, token_type="bearer")

    return user_schema.UserWithToken(user=user, token=access_token)
