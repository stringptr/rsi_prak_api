from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Numeric
from sqlalchemy.orm.properties import ForeignKey
from app.db.base_model import Base
from app.models.users import User


class Blog(Base):
    __tablename__: str = "blogs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    judul: Mapped[str] = mapped_column(String(48), nullable=False)
    isi: Mapped[str] = mapped_column(String(255), nullable=False)
    pembuat: Mapped[int] = mapped_column(Numeric, ForeignKey(User.id))
