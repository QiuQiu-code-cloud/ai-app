# _*_coding : utf-8 _*_
# @Time : 2026/12/17 14:16
# @Auther : 谢启超
# @File : main_test
# @Project : ai-app

"""
FastAPI 路由层:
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
from models import CreateTodo, UpdateTodo, ResponseTodo
import storage

app = FastAPI(
    title="TODO API",
    description="项目 1 起步：FastAPI + JSON 文件存储的增删改查",
    version="1.0.0"
)


@app.get(path="/todos", response_model=list[ResponseTodo], summary="查询全部")
def list_todos():
    return storage.get_all()


@app.get(path="/todos/{todo_id}", response_model=ResponseTodo, summary="按id查询")
def get_todo(todo_id: int):
    todo = storage.get_by_id(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="TODO 不存在")
    return todo


@app.post(path="/todos", response_model=ResponseTodo, status_code=201, summary="添加数据")
def create_todo(todo: CreateTodo):
    return storage.create(todo.title, todo.completed)


@app.put(path="/todos/{todo_id}", response_model=ResponseTodo, summary="修改数据")
def update_todo(todo_id: int, todo: UpdateTodo):
    update = storage.update(todo_id, todo.title, todo.completed)
    if not update:
        raise HTTPException(status_code=404, detail="TODO 不存在")
    return update


@app.delete(path="/todos/{todo_id}", status_code=204, summary="删除数据")
def delete_todo(todo_id: int):
    # 204 No Content：不能有响应体，所以不写 response_model，函数返回 None
    r = storage.delete(todo_id)
    if not r:
        raise HTTPException(status_code=404, detail="TODO 不存在")
