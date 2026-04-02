from pydantic import BaseModel, Field


class BlogBase(BaseModel):
    judul: str = Field(..., min_length=1, max_length=48)
    isi: str = Field(..., min_length=1, max_length=255)


class Blog(BlogBase):
    id: int = Field(..., ge=1)
