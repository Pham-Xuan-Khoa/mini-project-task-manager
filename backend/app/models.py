from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, DateTime, Text, Date, ForeignKey, func

from app.database import Base



class User(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    user_name:Mapped[str] = mapped_column(String, nullable=False)
    email:Mapped[str] = mapped_column(String, unique=True, nullable=False)
    password_hash:Mapped[str] = mapped_column(String, nullable=False)
    created_at:Mapped[DateTime] = mapped_column(DateTime, nullable=False)

class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False)

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str|None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default="pending"
    )
    priority: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default="medium"
    )
    due_date: Mapped[Date|None] = mapped_column(
        Date,
        nullable=True
    )
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )
    category_id: Mapped[int|None] = mapped_column(
        Integer,
        ForeignKey("categories.id"),
        nullable=True
    )
    from sqlalchemy import func

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )
