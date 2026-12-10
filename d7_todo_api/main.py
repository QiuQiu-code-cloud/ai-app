"""TODO REST API —— FastAPI 路由层。

5 个标准 RESTful 接口：
  GET    /todos          查询列表（200）
  GET    /todos/{id}     查询单个（200 / 404）
  POST   /todos          创建（201）
  PUT    /todos/{id}     全量更新（200 / 404）
  DELETE /todos/{id}     删除（204 / 404）

启动：在 d7_todo_api 目录执行  uvicorn main:app --reload
文档：http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, HTTPException

import storage
from models import TodoCreate, TodoResponse, TodoUpdate

app = FastAPI(
    title="TODO API",
    description="项目 1 起步：FastAPI + JSON 文件存储的增删改查",
    version="1.0.0",
)


@app.get("/todos", response_model=list[TodoResponse], summary="查询 TODO 列表")
def list_todos():
    return storage.get_all()


@app.get("/todos/{todo_id}", response_model=TodoResponse, summary="查询单个 TODO")
def get_todo(todo_id: int):
    todo = storage.get_by_id(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="TODO 不存在")
    return todo


@app.post("/todos", response_model=TodoResponse, status_code=201, summary="创建 TODO")
def create_todo(todo: TodoCreate):
    return storage.create(todo.title, todo.completed)


@app.put("/todos/{todo_id}", response_model=TodoResponse, summary="更新 TODO（全量）")
def update_todo(todo_id: int, todo: TodoUpdate):
    updated = storage.update(todo_id, todo.title, todo.completed)
    if not updated:
        raise HTTPException(status_code=404, detail="TODO 不存在")
    return updated


@app.delete("/todos/{todo_id}", status_code=204, summary="删除 TODO")
def delete_todo(todo_id: int):
    # 204 No Content：不能有响应体，所以不写 response_model，函数返回 None
    if not storage.delete(todo_id):
        raise HTTPException(status_code=404, detail="TODO 不存在")
