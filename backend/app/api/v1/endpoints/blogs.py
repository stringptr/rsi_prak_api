from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import app.schemas.blogs as blog_schema
import app.services.blogs as blog_service
from app.db.session import get_db
from app.repositories.blogs import blog_repo
from app.core.security import get_current_user

router = APIRouter()


@router.post("/", response_model=blog_schema.Blog)
def create(
    blog_in: blog_schema.BlogBase,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    res = blog_service.create(db=db, blog_in=blog_in, user_id=user_id)
    return res


@router.get("/{blog_id}", response_model=blog_schema.Blog)
def get(blog_id: int, db: Session = Depends(get_db)):
    res = blog_repo.get_blog(db=db, blog_id=blog_id)
    if not res:
        raise HTTPException(status_code=404, detail="Not Found")
    return res


@router.patch("/{blog_id}", response_model=blog_schema.BlogWithId)
def update(
    blog_id: int,
    blog_in: blog_schema.BlogBase,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    res = blog_service.update(
        db=db,
        blog_in=blog_schema.BlogWithId(
            id=blog_id, judul=blog_in.judul, isi=blog_in.isi
        ),
        user_id=user_id,
    )
    return res


@router.delete("/{blog_id}")
def delete(
    blog_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    res = blog_service.delete(
        db=db,
        blog_id=blog_id,
        user_id=user_id,
    )
    if res:
        return "Deleted Successfully"
