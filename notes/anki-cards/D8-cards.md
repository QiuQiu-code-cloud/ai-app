---
tags: [anki-cards]
deck: AI应用开发
---

# D8 · HTTP 与调试（卡片）

START
问答题
正面: 一次 HTTP 请求由哪几部分组成？
背面: 请求行（方法+路径+协议版本）、请求头（Content-Type/Authorization 等元信息）、空行、请求体（GET 通常没有）
Tags: D8 HTTP
END

START
问答题
正面: 200 / 201 / 204 各表示什么？
背面: 200 成功有响应体；201 创建成功（POST 用）；204 成功但无响应体（DELETE 用）
Tags: D8 状态码
END

START
问答题
正面: 400 / 401 / 403 / 404 怎么区分？
背面: 400 请求本身格式/参数错；401 未认证（不知道你是谁）；403 无权限（知道你是谁但没资格）；404 资源不存在
Tags: D8 状态码
END

START
问答题
正面: 422 和 400 的区别？
背面: 422 是"格式能解析但内容校验不过"（Pydantic 校验失败 FastAPI 自动返回）；400 是请求根本不符合约定格式
Tags: D8 状态码
END

START
问答题
正面: 500 是谁的错？怎么排查？
背面: 服务器内部错误，是后端代码的锅（不是客户端发错了）。看后端终端的 traceback 定位
Tags: D8 状态码
END

START
问答题
正面: 什么是幂等？哪些 HTTP 方法幂等？
背面: 同一请求执行一次和多次结果相同。GET/PUT/DELETE 幂等；POST 不幂等（发 N 次建 N 条），所以创建用 POST 更新用 PUT
Tags: D8 HTTP
END

START
问答题
正面: Content-Type: application/json 头的作用？
背面: 声明请求体/响应体是 JSON 格式，服务器（Pydantic）据此解析；发 POST 忘了这个头会被当作纯文本导致 422
Tags: D8 HTTP
END

START
问答题
正面: Authorization: Bearer <token> 头用来做什么？
背面: 携带身份凭证，服务器验证 token 后知道"你是谁"；D12 JWT 鉴权就用它
Tags: D8 HTTP
END

START
问答题
正面: openapi.json 是什么？Apifox 为什么能一键导入？
背面: FastAPI 自动生成的接口描述规范（OpenAPI/Swagger 格式），包含所有路由、参数、请求体示例；Apifox 读取它自动建出全部接口
Tags: D8 调试工具
END

START
问答题
正面: JSON 和 Python dict 的语法差异？
背面: JSON 键必须双引号、不能尾逗号、不能注释、None 写成 null、True/False 写成 true/false
Tags: D8 JSON
END
