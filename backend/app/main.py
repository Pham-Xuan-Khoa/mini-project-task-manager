from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.models import Task, Category, User
from app.schemas import TaskResponse, TaskCreate, TaskUpdate, CategoryResponse, CategoryCreate, CategoryUpdate, UserCreate, UserResponse, UserLogin, Token

from app.security import hash_password, verify_password, create_access_token

app = FastAPI() # khoi tao ung dung

@app.get("/") # dang ky API get tai ung dung

def home(): # ham xu ly khi co yeu cau truy cap API
    return {"message": "Welcome to Task Manager API"} # Tra ve dux lieu JSON cho Client

@app.get("/tasks", response_model=list[TaskResponse]) # FastAPI sẽ tự động gọi get_db() và truyền database session vào hàm API.
def get_tasks(db: Session = Depends(get_db)):
    tasks = db.query(Task).all()
    return tasks
"""" Tương đương với SELECT * FROM tasks"""

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first() 
    """ Tìm task có mã là task_id"""
    
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task

@app.post("/tasks", response_model=TaskResponse)
def create_task(
    task_data: TaskCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
    ):
    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        priority=task_data.priority,
        due_date=task_data.due_date,
        user_id=current_user.id,
        category_id=task_data.category_id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db)
):
    # Bước 1: Tìm Task theo ID
    task = db.query(Task).filter(Task.id == task_id).first()
    # Bước 2: Kiểm tra Task có tồn tại không
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    # Bước 3: Lấy các trường được gửi từ client
    update_data = task_data.model_dump(exclude_unset=True)
    # Bước 4: Cập nhật các thuộc tính
    for key, value in update_data.items():
        setattr(task, key, value)

    # Bước 5: Lưu thay đổi
    db.commit()
    # Bước 6: Đồng bộ dữ liệu
    db.refresh(task)

    return task
    

@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    # Bước 1: Tìm Task theo ID
    task = db.query(Task).filter(Task.id == task_id).first()

    # Bước 2: Kiểm tra Task có tồn tại không
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    # Bước 3: Xóa Task
    db.delete(task)

    # Bước 4: Lưu thay đổi
    db.commit()

    return {"message": "Task deleted successfully"}

@app.post("/categories", response_model=CategoryResponse)
def create_category(
    category_data: CategoryCreate,
    db: Session = Depends(get_db)
):
    # Bước 1: Tạo đối tượng Category
    category = Category(**category_data.model_dump())

    # Bước 2: Thêm vào Database session
    db.add(category)

    # Bước 3: Lưu dữ liệu
    db.commit()

    # Bước 4: Làm mới đối tượng
    db.refresh(category)

    # Bước 5: Trả về Category
    return category

@app.get("/categories", response_model=list[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(Category).all()
    return categories

@app.get("/categories/{category_id}", response_model=CategoryResponse)
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return category

@app.put("/categories/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    category_data: CategoryUpdate,
    db: Session = Depends(get_db)
):
    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    update_data = category_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(category, key, value)

    db.commit()

    db.refresh(category)

    return category

@app.delete("categories/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = db.query(Category).filter(
        Category.id == category_id
        ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    # Bước 3: Tìm các Task đang sử dụng Category
    tasks = db.query(Task).filter(
        Task.category_id == category_id
    ).all()

    # Bước 4: Bỏ liên kết category khỏi khác Task
    for task in tasks:
        task.category_id = None

    db.delete(category)
    db.commit()

    return {"message": "Category deleted successfully"}

@app.post("/auth/register", response_model=UserResponse)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    exiting_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if exiting_user :
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    hashed_password = hash_password(user_data.password)

    new_user = User(
        user_name = user_data.user_name,
        email = user_data.email,
        password_hash = hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@app.post("/auth/login", response_model=Token)
def login_user(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        user_data.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        {"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }