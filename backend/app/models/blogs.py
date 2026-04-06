from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Numeric, Integer
from sqlalchemy.orm.properties import ForeignKey
from app.db.base_model import Base


class Blog(Base):
    __tablename__: str = "blogs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    judul: Mapped[str] = mapped_column(String(48), nullable=False)
    isi: Mapped[str] = mapped_column(String(255), nullable=False)
    id_pembuat: Mapped[int] = mapped_column(ForeignKey("users.id"))

    pembuat: Mapped["User"] = relationship("User", back_populates="blog")
