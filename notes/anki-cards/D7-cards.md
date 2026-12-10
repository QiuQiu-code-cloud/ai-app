---
tags: [anki-cards]
deck: AI应用开发
---

# D7 · 周复盘 + TODO REST API（卡片）

START
问答题
正面: RESTful 的核心思想是什么？
背面: URL 只放资源名词，动作用 HTTP 方法表达：GET 查询、POST 创建、PUT 更新、DELETE 删除
Tags: D7 RESTful
END

START
问答题
正面: TODO 增删改查 5 个接口的 URL 和方法分别是什么？
背面: GET /todos 列表、GET /todos/{id} 单个、POST /todos 创建、PUT /todos/{id} 更新、DELETE /todos/{id} 删除
Tags: D7 RESTful
END

START
问答题
正面: POST 和 PUT 有什么区别？
背面: POST 用于创建资源（ID 由服务端生成，可重复提交产生多条）；PUT 用于全量更新指定资源（幂等，重复调用结果相同）
Tags: D7 RESTful
END

START
问答题
正面: 什么是幂等？哪些 HTTP 方法是幂等的？
背面: 同一请求执行一次和执行多次结果相同。GET、PUT、DELETE 幂等；POST 不幂等（会创建多条）
Tags: D7 RESTful
END

START
问答题
正面: 200 / 201 / 204 / 404 / 422 各表示什么？
背面: 200 成功有响应体；201 创建成功；204 成功无响应体（删除常用）；404 资源不存在；422 请求体校验失败（FastAPI 自动返回）
Tags: D7 状态码
END

START
问答题
正面: FastAPI 的 response_model 有什么作用？
背面: 声明响应体结构：自动序列化、过滤多余字段、生成 /docs 文档的响应示例
Tags: D7 FastAPI
END

START
问答题
正面: 删除接口返回 204 时要注意什么？
背面: 204 无响应体，不能写 response_model，函数也不要 return 任何内容，否则报错
Tags: D7 FastAPI
END

START
问答题
正面: Pydantic 模型中 Field(..., min_length=1) 里的 ... 表示什么？
背面: 表示该字段必填（无默认值）；如果给默认值则用具体值替代 ...
Tags: D7 Pydantic
END

START
问答题
正面: 为什么用 max(id)+1 生成 ID，而不是 len(todos)+1？
背面: 删除中间某条后 len+1 会与已有最大 ID 重复；max+1 始终取当前最大值加一，不会重复
Tags: D7 设计
END

START
问答题
正面: json.dumps 写中文时为什么要 ensure_ascii=False？
背面: 默认会把中文转成 \uXXXX 转义序列，可读性差；ensure_ascii=False 保留中文原文，同时读写都要 encoding="utf-8"
Tags: D7 JSON
END

START
问答题
正面: 为什么要把 storage.py（存储层）和 main.py（路由层）分开？
背面: 解耦：D11 换 SQLite 时只需重写存储层，路由层代码不动；各层职责单一，便于测试和维护
Tags: D7 架构
END

START
问答题
正面: uvicorn main:app --reload 中 main:app 是什么意思？
背面: main 是文件名 main.py（模块名），app 是文件里的 FastAPI 实例名；--reload 表示代码改动后自动重启
Tags: D7 FastAPI
END
