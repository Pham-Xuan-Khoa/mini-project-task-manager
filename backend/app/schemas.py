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

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: str = "pending"
    priority: str = "medium"
    due_date: date | None = None
    category_id: int | None = None

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    priority: str | None = None
    due_date: date | None = None
    category_id: int | None = None

class CategoryCreate(BaseModel):
    name: str
    user_id: int

class CategoryResponse(BaseModel):
    id: int
    name: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)

class CategoryUpdate(BaseModel):
    name: str | None = None

class UserCreate(BaseModel):
    user_name: str
    email : str
    password: str

class UserResponse(BaseModel):
    id: int
    user_name: str
    email: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str