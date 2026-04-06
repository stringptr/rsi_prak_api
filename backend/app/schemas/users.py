from pydantic import BaseModel, Field, ConfigDict
from app.schemas.auths import BearerToken
from app.schemas.blogs import BlogWithId


class UserBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    nama: str = Field(..., min_length=1, max_length=100)
    nim: str = Field(..., min_length=8, max_length=8)
    kelas: str = Field(..., max_length=1)


class UserRegister(UserBase):
    pass


class User(UserBase):
    id: int = Field(..., ge=1)


class UserWithToken(BaseModel):
    user: User | UserBase
    token: BearerToken


class UserWithBlog(UserBase):
    blog: list[BlogWithId] = []
