"""
TestClient 自测 D5 的三个接口 + 校验失败分支。
TestClient:是FastAPI官方提供的测试客户端，底层使用httpx
核心作用：它的核心作用是：在不启动真实服务器（不占用端口、不打开浏览器）的情况下，
在代码内部模拟前端发送 HTTP 请求，以此来验证你写的 FastAPI 接口逻辑和状态码是否完全正确。
"""
from fastapi.testclient import TestClient

from main import app

# TestClient(app)包裹 app实例，client相当于“虚拟的浏览器或前端”
client = TestClient(app)


def main() -> None:
    """
    以这个为例：
    client.get("/todos") 模拟发送get请求，返回值r就是服务器返回的响应
    assert r.status_code == 200：表示：我断言这个响应码一定是200，不是的话
    程序立即在这里崩溃报错 -----这是测试用例最核心的语法
    r.json()：把服务器返回的 JSON 字符串转成 Python 字典/列表并打印出来
    """
    print("== 1. GET /todos（初始列表）==")
    r = client.get("/todos")
    assert r.status_code == 200
    print(r.status_code, r.json())

    print("\n== 2. GET /todos/1（存在）==")
    r = client.get("/todos/1")
    assert r.status_code == 200
    print(r.status_code, r.json())

    print("\n== 3. GET /todos/999（不存在）==")
    r = client.get("/todos/999")
    assert r.status_code == 404
    print(r.status_code, r.json())

    # json={...}：模拟前端提交表单数据。TestClient 会自动把它转成 JSON 格式发给后端。
    print("\n== 4. POST /todos（正常）==")
    r = client.post("/todos", json={"title": "练手任务"})
    assert r.status_code == 201
    new_id = r.json()["id"]
    print(r.status_code, r.json())

    print("\n== 5. POST /todos（空标题 → 422）==")
    r = client.post("/todos", json={"title": ""})
    assert r.status_code == 422
    print(r.status_code, "字段:", r.json()["detail"][0]["loc"])

    print("\n全部断言通过：GET 200/404、POST 201/422 均正常")


if __name__ == "__main__":
    main()
