# TODO REST API（项目 1 起步）

FastAPI + JSON 文件存储的增删改查练习项目。

## 技术栈

- Python 3.12
- FastAPI（Web 框架，自动生成 OpenAPI 文档）
- Pydantic（请求/响应数据校验）
- Uvicorn（ASGI 服务器）
- JSON 文件存储（后续 D11 替换为 SQLite）

## 项目结构

```
d7_todo_api/
├── main.py          # FastAPI 应用入口 + 路由（HTTP 层）
├── models.py        # Pydantic 请求/响应模型（数据校验层）
├── storage.py       # JSON 文件读写（存储层）
├── data/todos.json  # 数据文件
├── requirements.txt
└── README.md
```

三层分离：HTTP 层只处理请求响应，校验交给 Pydantic，读写交给存储层。

## 启动

```powershell
pip install -r requirements.txt
uvicorn main:app --reload
```

访问 <http://127.0.0.1:8000/docs> 在线测试所有接口。

## 接口列表

| 方法 | 路径 | 说明 | 成功码 |
|---|---|---|---|
| GET | /todos | 查询列表 | 200 |
| GET | /todos/{id} | 查询单个 | 200 / 404 |
| POST | /todos | 创建 | 201 |
| PUT | /todos/{id} | 全量更新 | 200 / 404 |
| DELETE | /todos/{id} | 删除 | 204 / 404 |

### 请求示例

创建：

```json
POST /todos
{"title": "学习 FastAPI", "completed": false}
```

更新（全量替换，两个字段都要给）：

```json
PUT /todos/1
{"title": "学习 FastAPI 进阶", "completed": true}
```

## 学习要点

- RESTful：URL 是资源名词，动作用 HTTP 方法表达
- 状态码语义：201 创建、204 删除无响应体、404 资源不存在
- `response_model` 自动过滤字段并生成文档
- 存储层与 HTTP 层解耦，方便 D11 切换 SQLite
