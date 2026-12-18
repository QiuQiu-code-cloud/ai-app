# _*_coding : utf-8 _*_
# @Time : 2026/12/15 11:02
# @Auther : 谢启超
# @File : main_test
# @Project : ai-app
from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

# title和version是：给自动生成的接口文档（Swagger UI）显示用的，不会影响实际的业务代码逻辑。
app = FastAPI(title="进阶：配置CORS，注入DEPENDS，422异常统一格式",version="2.0.0")

# ===== 配置CORS =====
app.add_middleware(
    CORSMiddleware,
    allow_origins=[  # 易错点：容易把=写成:
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# RequestValidationError：pydantic校验失败，”请求参数校验失败“的异常类
# @app.exception_handler(...Error): 这是FastAPI提供的修饰器：注册一个全局异常处理器，专门捕获任何地方
# 抛出的 某某异常，都会自动跳到下面这个函数
# ===== 统一异常处理 =====
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # JSONResponse：需要从 `fastapi.responses` 导入。它负责把 Python 字典转成 JSON 响应给前端
    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": "参数校验失败",
            "errors": exc.errors(),  # 原来的 detail 数组
        }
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
    """响应模型:过滤author_id内部字段"""
    id: int
    title: str
    completed: bool


# =====Depends: 分页 =====
def get_pagination(page: int = 1, size: int = 20):
    if page < 1: # 400 表示请求格式错误
        raise HTTPException(status_code=400, detail="page必须 >= 1")
    if size < 1 or size > 100:
        raise HTTPException(status_code=400, detail="size必须在1~100之间")
    skip = (page - 1) * size
    return {"limit": size, "skip": skip}


# ===== 路由 =====
@app.get("/todos", response_model=list[TodoResponse], summary="查询列表（支持分页）")
def list_todos(pagination: dict = Depends(get_pagination)):
    skip = pagination["skip"]
    limit = pagination['limit']
    return _todos[skip:skip + limit]


@app.get("/todos/{todo_id}", response_model=TodoResponse, summary="按照id查询")
def todo_by_id(todo_id: int):
    todo = next((item for item in _todos if item["id"] == todo_id), None)
    if todo is None:
        raise HTTPException(status_code=404, detail="TODO不存在")
    return todo


@app.post("/todos", response_model=TodoResponse, status_code=201, summary="创建成功")
def create_todo(todo: TodoCreate):
    new_id = max((t["id"] for t in _todos), default=0) + 1
    # model_dump()是pydantic的核心方法，作用：将pydantic对象实例，转成普通的python字典
    # 例如：前端发过来的JSON数据被FastAPI用TodoCreate模型接收并校验后，todo在函数里是一个pydantic对象
    # 不能把它当字典使用。
    new_item = {"id": new_id, **todo.model_dump(), "author_id": 1}
    _todos.append(new_item)
    return new_item


# /todos{todo_id}：一个URL模板，它声明一个路由参数，例如：/todos/1  /todos/2都可以匹配到这个接口
# todo_id: int：FastAPI看到函数参数名 与 路由里的占位符 同名(todo_id)，就自动把URL
# 里的对应的值提起出来，并把值自动转成整数，赋值给这个参数
"""
    如果URL写成 ‘/todos’ FastAPI会把它当作查询参数，也就是你必须请求 PUT /todos?todo_id=5，而不是 PUT /todos/5。
    这种做法不符合RESTful规范：更新某个具体资源，标准做法是把资源 ID 放在路径里
    另外FastAPI可以根据参数的类型判断数据源：
        1.普通基础类型
            如果没有在路径里声明，，FastAPI 默认认为它是 查询参数。即 URL 里的 ?todo_id=1
        2.Pydantic模型类型（如 TodoUpdate 继承自 BaseModel）
            FastAPI以看类型是BaseModel的子类，会认定：这厮请求体RequestBody，我要取解析客户端发来的JSON数据
            所以它绝对不会去 URL 里找 todo，而是去读取 HTTP 请求的 Body 部分
"""


@app.put("/todos/{todo_id}", response_model=TodoResponse, summary="更新数据")
def update_todo(todo_id: int, todo: TodoUpdate):
    for item in _todos:
        if item["id"] == todo_id:
            item["title"] = todo.title
            item["completed"] = todo.completed
            return item
    raise HTTPException(status_code=404, detail="TODO 不存在")


# 这个方法一：内存与性能比较差，每次删除都新建一个列表，再通过 _todos[:] = ... 覆盖回去。数据量大时内存开销更大。
@app.delete("/todos/{todo_id}", status_code=204, summary="删除数据")
def delete_todo(todo_id: int):
    """
    方法一：
    old_len = len(_todos)
    _todos[:] = [t for t in _todos if t["id"] != todo_id]
    new_len = len(_todos)
    if old_len != new_len:
        return
    raise HTTPException(status_code=404, detail="TODO 不存在")
    """
    for i, t in enumerate(_todos):
        if t["id"] == todo_id:
            _todos.pop(i)
            return
    raise HTTPException(status_code=404, detail="TODO 不存在")



