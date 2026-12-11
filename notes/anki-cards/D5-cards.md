---
tags: [anki-cards]
deck: AI应用开发
---

# D5 · FastAPI 入门（卡片）

START
问答题
正面: FastAPI 是什么？三个核心优势？
背面: 现代 Python Web 框架，底层 Starlette+Pydantic。快（比 Flask 快 10x）、类型注解即校验（函数签名自动做参数校验）、自动文档（/docs 可交互）
Tags: D5 FastAPI
END

START
问答题
正面: 路径参数和查询参数的区别？
背面: 路径参数写在 URL 路径里 /users/{id}，必填；查询参数写在 URL 末尾 ?q=xx&page=1，有默认值就可选
Tags: D5 FastAPI
END

START
问答题
正面: Pydantic Field(..., min_length=1) 里的 ... 表示什么？
背面: 表示该字段必填（无默认值）。如果给默认值就写具体值，如 Field(default=False)
Tags: D5 Pydantic
END

START
问答题
正面: Pydantic 模型声明请求体后，FastAPI 自动做了哪些事？
背面: 字段类型校验、必填/可选校验、自动生成 /docs 里的请求体示例，校验失败返回 422
Tags: D5 Pydantic
END

START
问答题
正面: uvicorn main:app --reload 中 main:app 是什么意思？
背面: main 是文件名 main.py（模块名），app 是文件里的 FastAPI 实例；--reload 表示代码改动后自动重启
Tags: D5 FastAPI
END

START
问答题
正面: HTTPException(status_code=404, detail="XXX") 的作用？
背面: 主动抛出 HTTP 异常，FastAPI 会把它序列化成 {detail: "XXX"} 返回客户端；路由里任何位置都能 raise
Tags: D5 FastAPI
END

START
问答题
正面: POST 创建资源的 status_code 应该写什么？为什么？
背面: 应该写 status_code=201。语义上 201 表示"创建成功"，比默认 200 更准确
Tags: D5 FastAPI
END

START
问答题
正面: FastAPI /docs 页面能做什么？
背面: 自动生成可交互的 Swagger UI 文档：每个接口展开看参数、请求体、响应示例；点 Try it out 可以真实调用
Tags: D5 FastAPI
END
