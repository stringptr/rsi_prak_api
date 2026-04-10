from fastapi import HTTPException
from sqlalchemy.orm import Session
import app.schemas.blogs as blog_schema
from app.repositories.blogs import BlogModel, blog_repo
from app.core.security import get_current_user


def create(
    db: Session, blog_in: blog_schema.BlogBase, user_id: int
) -> blog_schema.Blog:
    blog = blog_schema.BlogWithIdPembuat(
        isi=blog_in.isi, judul=blog_in.judul, id_pembuat=user_id
    )
    blog_model = blog_repo.create_blog(db=db, blog_in=blog)
    return blog_schema.Blog.model_validate(blog_model)


def update(db: Session, blog_in: blog_schema.BlogWithId, user_id: int) -> BlogModel:
    blog = blog_schema.BlogWithIdPembuat(
        isi=blog_in.isi, judul=blog_in.judul, id_pembuat=user_id
    )
    current_blog = blog_repo.get_blog(db=db, blog_id=blog_in.id)
    is_owner = current_blog.id_pembuat == user_id
    if is_owner:
        blog_model = blog_repo.update_blog(db=db, blog_in=blog_in)
        blog_return = BlogModel(
            id=blog_in.id, judul=blog_model.judul, isi=blog_model.isi
        )
        return blog_return
    else:
        raise HTTPException(status_code=401, detail="Unauthorized.")


def delete(db: Session, blog_id: int, user_id: int):
    blog = blog_repo.get_blog(db=db, blog_id=blog_id)
    is_owner = blog.id_pembuat == user_id
    if is_owner:
        blog_model = blog_repo.delete_blog(db=db, blog_id=blog_id)
        return blog_model
    else:
        raise HTTPException(status_code=401, detail="Unauthorized.")
