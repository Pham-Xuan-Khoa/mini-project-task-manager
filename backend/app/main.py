from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import Task, Category
from app.schemas import TaskResponse, TaskCreate, TaskUpdate, CategoryResponse, CategoryCreate, CategoryUpdate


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
def create_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    # Tạo đối tượng Task từ dữ liệu nhận được
    task = Task(**task_data.model_dump())    
    # Thêm đối tượng vào session
    db.add(task)
    # Commit transaction
    db.commit()
    # Refresh đối tượng
    db.refresh(task)
    # Trả về đối tượng Task
    return task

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
