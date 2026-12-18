# _*_coding : utf-8 _*_
# @Time : 2026/12/16 17:54
# @Auther : 谢启超
# @File : models.py
# @Project : ai-app
from pydantic import BaseModel, Field


class BaseTodo(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="任务名")
    completed: bool = Field(default=False, description="是否完成标志")


class CreateTodo(BaseTodo):
    """POST 请求体。继承 TodoBase，无需额外字段。"""


class UpdateTodo(BaseTodo):
    """PUT请求：全量替换，因此同样要求 title 必填"""


class ResponseTodo(BaseTodo):
    id: int = Field(..., description="任务ID，由服务器生成")