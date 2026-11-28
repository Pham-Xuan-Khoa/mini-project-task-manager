from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import TaskResponse

from app.dependencies import get_db
from app.models import Task

app = FastAPI() # khoi tao ung dung

@app.get("/") # dang ky API get tai ung dung

def home(): # ham xu ly khi co yeu cau truy cap API
    return {"message": "Welcome to Task Manager API"} # Tra ve dux lieu JSON cho Client

@app.get("/tasks") # dang ky API tasks

def get_tasks(db:Session = Depends(get_db), response_model=list[TaskResponse]): # yêu cầu FastApi gọi get_db cung cấp session cho API
    tasks = db.query(Task).all() # Tạo truy vấn với model task tướng ứng với bảng tasks và lấy tất cả các bản ghi 
     # Ham tra ve danh sach cong viec
    return tasks

@app.get("/tasks/{task_id}") # tra ve thong tin cua mot task cu the

def get_task(task_id: int):
    for task in tasks:
        if (task["id"] == task_id):
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    ) 

@app.post("/tasks")
def create_task(task: dict): # tao cong viec
    new_task = {
        "id": len(tasks) + 1,
        "title": task["title"]
    }

    tasks.append(new_task)
    return new_task

@app.put("/tasks/{id}")

def update_task(id: int, title: str):
    for task in tasks:
        if task["id"] == id:
            task["title"] = title
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

@app.delete("/tasks/{id}")

def delete_task(id: int):
    for task in tasks:
        if task["id"] == id:
            tasks.remove(task)
            return "Task is deleted"

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )