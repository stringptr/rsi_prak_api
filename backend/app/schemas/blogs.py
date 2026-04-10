from pydantic import BaseModel, Field, ConfigDict


class BlogBase(BaseModel):
    judul: str = Field(..., min_length=1, max_length=48)
    isi: str = Field(..., min_length=1, max_length=255)
    model_config = ConfigDict(from_attributes=True)


class BlogWithId(BlogBase):
    id: int = Field(..., ge=1)


class BlogWithIdPembuat(BlogBase):
    id_pembuat: int = Field(..., ge=1)


class Blog(BlogWithId):
    id_pembuat: int = Field(..., ge=1)
    model_config = ConfigDict(from_attributes=True)
