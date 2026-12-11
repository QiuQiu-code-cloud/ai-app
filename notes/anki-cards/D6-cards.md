---
tags: [anki-cards]
deck: AI应用开发
---

# D6 · FastAPI 进阶（卡片）

START
问答题
正面: CORS 是什么？为什么需要它？
背面: 跨源资源共享，解决浏览器同源策略限制。前端跑 5173、后端跑 8000，不同源，浏览器默认不让前端直接请求后端
Tags: D6 CORS
END

START
问答题
正面: FastAPI 里怎么配置 CORS？allow_origins 写什么？
背面: app.add_middleware(CORSMiddleware, ...)。allow_origins 写前端地址（如 http://localhost:5173）；开发期可以 ["*"]，生产必须写死域名
Tags: D6 CORS
END

START
问答题
正面: Depends() 的核心用途是什么？
背面: 把公共逻辑（分页参数、权限校验）抽成依赖函数，需要的接口加 Depends 自动调用。改一处全项目生效
Tags: D6 Depends
END

START
问答题
正面: Depends 里的分页参数校验（page >= 1）为什么要在依赖里做？
背面: 所有列表接口都要校验，写在依赖函数里只写一次；接口函数只关心业务逻辑，DRY 原则
Tags: D6 Depends
END

START
问答题
正面: response_model 有什么作用？
背面: 1) 自动过滤多余字段（如 author_id 不返回）；2) 生成 /docs 里的响应示例和类型。加在路由装饰器上
Tags: D6 response_model
END

START
问答题
正面: response_model 放在路由装饰器上和直接返回 dict 有什么区别？
背面: 有 response_model 时 FastAPI 会自动把返回对象转成 Pydantic 模型、过滤不在模型里的字段、生成文档示例；没写就原样返回，无过滤无文档
Tags: D6 response_model
END

START
问答题
正面: 401 和 403 的区别？
背面: 401 未认证（没登录/没带 token）；403 无权限（登录了但角色不够，如普通用户不能访问 admin 接口）
Tags: D6 状态码
END

START
问答题
正面: FastAPI 怎么把 Pydantic 的 422 校验异常格式化成统一 JSON？
背面: 用 @app.exception_handler(RequestValidationError) 注册异常处理器，自定义返回格式如 {"code":422,"message":"...","errors":[...]}
Tags: D6 异常
END
