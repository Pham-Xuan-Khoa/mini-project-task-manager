import os

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)

# 1. Tạo Engine
engine = create_engine( # kết nối python với postgresql in ra các câu lệnh SQL trên terminal
    DATABASE_URL,
    echo=True
)

# 2. Tạo SessionLocal
SessionLocal = sessionmaker( # tạo các phiên bản làm việc với database
    bind=engine,
    autoflush=False,
    autocommit=False
)

# 3. Tạo Base
class Base(DeclarativeBase): # lớp cha cho các ORM sau này
    pass