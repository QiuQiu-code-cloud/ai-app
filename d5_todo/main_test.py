# _*_coding : utf-8 _*_
# @Time : 2026/12/12 14:06
# @Auther : 谢启超
# @File : mian_test
# @Project : ai-app
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException

# 创建FastAPI对象
app = FastAPI(title="TODO API 入门示例")

# 假设这是内存里存储的数据（重启就会被清空，后面会持久化）
_todos = [{"id": 1, "title": "吃早餐", "complete": True}]


# Pydantic请求体（Post）
class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=122)
    complete: bool = False


@app.get("/todos")
def list_todos():
    """GET /todos —— 查列表"""
    return _todos


# 按id查询某一条todo
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    todo = next((item for item in _todos if item["id"] == todo_id), None)
    if todo is None:
        raise HTTPException(status_code= 404, detail="TODO不存在")
    return todo


"""
@app.post:这是一个POST请求
status_code=201：告诉前端如果创建成功返回的HTTP状态码是201，不是默认的200
todo: TodoCreate：会把前端的JSON提取出来，并用TodoCreate模型进行校验，校验成功后转成一个Pydantic对象
todo.model_dump()：把 Pydantic 对象转换回普通的 Python 字典
"""


@app.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):
    id = max((item["id"] for item in _todos), default=0) + 1
    # **（双星号解包）：把两个字段合在一起
    new_todo = {"id": id, **todo.model_dump()}
    _todos.append(new_todo)
    # 把刚创建好的完整对象返回给前端（包含生成的 id），让前端知道创建成功，并且拿到了 ID。
    return new_todo
