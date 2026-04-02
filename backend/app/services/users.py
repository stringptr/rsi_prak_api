from sqlalchemy.orm import Session
import app.schemas.users as user_schema
from app.repositories.users import user_repo
from app.core.security import create_access_token
import app.schemas.auths as auths


def register(db: Session, user_in: user_schema.UserRegister):
    new_user_model = user_repo.create_user(db=db, user_in=user_in)
    new_user = user_schema.User.model_validate(new_user_model)
    new_user_id = {"sub": str(new_user_model.id)}
    access_token_str = create_access_token(data=new_user_id)
    access_token = auths.BearerToken(access_token=access_token_str, token_type="bearer")
    return user_schema.UserWithToken(user=new_user, token=access_token)
