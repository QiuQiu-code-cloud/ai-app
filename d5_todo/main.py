"""FastAPI 入门：三个接口（GET 列表、GET 单个、POST 新增）。

启动：cd d5_todo && uvicorn main:app --reload
文档：http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="TODO API 入门示例")

# 内存存储（重启就清空，D6 进阶换持久化）
_todos = [{"id": 1, "title": "示例任务", "completed": False}]


class TodoCreate(BaseModel):
    """POST 请求体：title 必填（1-200字符），completed 可选默认 False。"""
    title: str = Field(..., min_length=1, max_length=200, description="任务标题")
    completed: bool = Field(default=False, description="是否已完成")


@app.get("/todos", summary="查询 TODO 列表")
def list_todos():
    """GET /todos —— 返回全部 TODO。"""
    return _todos


@app.get("/todos/{todo_id}", summary="查询单个 TODO")
def get_todo(todo_id: int):
    """GET /todos/{id} —— 按 ID 查，不存在返回 404。"""
    todo = next((t for t in _todos if t["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="TODO 不存在")
    return todo


@app.post("/todos", status_code=201, summary="新增 TODO")
def create_todo(todo: TodoCreate):
    """POST /todos —— 新增，返回 201。"""
    new_id = max((t["id"] for t in _todos), default=0) + 1
    item = {"id": new_id, **todo.model_dump()}
    _todos.append(item)
    return item
