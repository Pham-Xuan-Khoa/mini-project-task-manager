from pwdlib import PasswordHash

import jwt
from datetime import datetime, timedelta, timezone

import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY is not configured")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

password_hash = PasswordHash.recommended() # tạo một đối tượng cấu hình hashing theo thuật toán được khuyến nghị

def hash_password(password: str) -> str: # Băm mật khẩu
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool: # Băm mật khẩu nhập vào so sánh với hash lưu trữ
    return password_hash.verify(password, hashed_password)

def create_access_token(data: int) -> str:
    to_encode = data.copy() # Sao chep Payloads ban đầu

    expire = datetime.now(timezone.utc) + timedelta( # Lấy thời gian hiện tại theo UTC, timedelta-> tính thời điểm hết hạn
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire}) #Thêm trường exp

    encoded_jwt = jwt.encode( # tạo JWT có chữ ký
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt

def verify_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload

    except jwt.InvalidTokenError:
        return None


