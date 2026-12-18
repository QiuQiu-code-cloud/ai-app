"""FastAPI 进阶：TODO API 完整 5 接口（CORS + Depends + response_model + 统一异常）。

启动：cd d6_todo && uvicorn main:app --reload
文档：http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

# ===== CORS =====
app = FastAPI(title="TODO API 完整示例", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== 统一异常处理 =====
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": "参数校验失败",
            "errors": exc.errors(),
        },
    )


# ===== 内存存储 =====
_todos = [
    {"id": 1, "title": "示例任务 1", "completed": False, "author_id": 1},
    {"id": 2, "title": "示例任务 2", "completed": True, "author_id": 1},
    {"id": 3, "title": "示例任务 3", "completed": False, "author_id": 2},
]


# ===== Pydantic 模型 =====
class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="任务标题")
    completed: bool = Field(default=False, description="是否已完成")


class TodoUpdate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    completed: bool


class TodoResponse(BaseModel):
    """响应模型：过滤掉 author_id 等内部字段。"""
    id: int
    title: str
    completed: bool


# ===== Depends：分页 =====
def get_pagination(page: int = 1, size: int = 20):
    """公共依赖：任何列表接口加 Depends 就能拿到分页参数。"""
    if page < 1:
        raise HTTPException(status_code=400, detail="page 必须 >= 1")
    if size < 1 or size > 100:
        raise HTTPException(status_code=400, detail="size 必须在 1-100 之间")
    skip = (page - 1) * size
    return {"skip": skip, "limit": size}


@app.get("/todos", response_model=list[TodoResponse], summary="查询列表（支持分页）")
def list_todos(pagination: dict = Depends(get_pagination)):
    skip = pagination["skip"]
    limit = pagination["limit"]
    return _todos[skip : skip + limit]


@app.get("/todos/{todo_id}", response_model=TodoResponse, summary="查询单个")
def get_todo(todo_id: int):
    todo = next((t for t in _todos if t["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="TODO 不存在")
    return todo


# POST 成功:默认也是200，但是RESRTful规范推荐使用201（表示创建成功），所以加status_code=201
@app.post("/todos", response_model=TodoResponse, status_code=201, summary="新增")
def create_todo(todo: TodoCreate):
    new_id = max((t["id"] for t in _todos), default=0) + 1
    item = {"id": new_id, **todo.model_dump(), "author_id": 1}
    _todos.append(item)
    return item


@app.put("/todos/{todo_id}", response_model=TodoResponse, summary="全量更新")
def update_todo(todo_id: int, todo: TodoUpdate):
    for t in _todos:
        if t["id"] == todo_id:
            t["title"] = todo.title
            t["completed"] = todo.completed
            return t
    raise HTTPException(status_code=404, detail="TODO 不存在")


@app.delete("/todos/{todo_id}", status_code=204, summary="删除")
def delete_todo(todo_id: int):
    for i, t in enumerate(_todos):
        if t["id"] == todo_id:
            _todos.pop(i)
            return
    raise HTTPException(status_code=404, detail="TODO 不存在")
