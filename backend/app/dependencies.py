from app.database import SessionLocal

def get_db():
    db = SessionLocal() # Tạo một Session mới

    try:
        yield db # cung cấp Session cho API sử dụng
    finally:# đảm bảo Session đóng sau khi chạy xong kể cả lỗi.
        db.close()