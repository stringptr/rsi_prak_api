from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from app.db.base_model import Base


class User(Base):
    __tablename__: str = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    nama: Mapped[str] = mapped_column(String(100), nullable=False)
    nim: Mapped[str] = mapped_column(
        String(8),
    )
    kelas: Mapped[str] = mapped_column(String(1), nullable=False)

    blog: Mapped[list["Blog"]] = relationship("Blog", back_populates="pembuat")
