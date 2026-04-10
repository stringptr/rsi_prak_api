from sqlalchemy import delete, select, update
from sqlalchemy.orm import Session
from app.repositories.base import BaseRepository
from app.models.blogs import Blog as BlogModel
import app.schemas.blogs as blog_schema


class BlogRepository(BaseRepository[BlogModel]):
    def get_blog(self, db: Session, *, blog_id: int) -> BlogModel:
        query = select(BlogModel).where(BlogModel.id == blog_id)
        result = db.execute(query).scalar_one_or_none()
        return result

    def create_blog(
        self, db: Session, *, blog_in: blog_schema.BlogWithIdPembuat
    ) -> BlogModel:
        new_blog = BlogModel(
            judul=blog_in.judul, isi=blog_in.isi, id_pembuat=blog_in.id_pembuat
        )
        db.add(new_blog)
        db.commit()
        db.refresh(new_blog)
        return new_blog

    def update_blog(self, db: Session, *, blog_in: blog_schema.BlogWithId) -> BlogModel:
        updated_blog = BlogModel(judul=blog_in.judul, isi=blog_in.isi)
        query = (
            update(BlogModel)
            .where(BlogModel.id == blog_in.id)
            .values(judul=blog_in.judul, isi=blog_in.isi)
        )
        _ = db.execute(query)
        db.commit()
        return updated_blog

    def delete_blog(self, db: Session, *, blog_id: int):
        query = delete(BlogModel).where(BlogModel.id == blog_id)
        _ = db.execute(query)
        db.commit()
        return True


blog_repo = BlogRepository(BlogModel)
