"""Pydantic 数据模型：定义请求/响应结构，自动生成 /docs 文档。"""
from pydantic import BaseModel, Field


class TodoBase(BaseModel):
    """公共字段：title 必填且限制长度，completed 默认 False。"""
    title: str = Field(..., min_length=1, max_length=200, description="任务标题")
    completed: bool = Field(default=False, description="是否已完成")


class TodoCreate(TodoBase):
    """POST 请求体。继承 TodoBase，无需额外字段。"""


class TodoUpdate(TodoBase):
    """PUT 请求体：全量替换，因此同样要求 title 必填。"""


class TodoResponse(TodoBase):
    """响应体：额外包含服务端生成的 id。"""
    id: int = Field(..., description="任务 ID，由服务端生成")
