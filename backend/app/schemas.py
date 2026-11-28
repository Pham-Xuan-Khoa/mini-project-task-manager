from pydantic import BaseModel, ConfigDict
from datetime import date, datetime

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str|None
    status: str
    priority: str
    due_date: date|None
    user_id: int
    category_id: int|None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
    """
        from_attributes=True cho phép Pydantic đọc dữ liệu trực tiếp từ các thuộc tính của đối tượng SQLAlchemy, thay vì yêu cầu dữ liệu phải là một dictionary.
    """