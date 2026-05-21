from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    author: Mapped[str] = mapped_column(String(255), nullable=False)
    genre: Mapped[str] = mapped_column(String(100), default="fiction")
    publication_year: Mapped[int] = mapped_column(Integer, default=2024)
    pages: Mapped[int] = mapped_column(Integer, default=100)
    isbn: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    available: Mapped[bool] = mapped_column(Boolean, default=True)

