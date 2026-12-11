"""TestClient 自测 D6 进阶版 TODO API：5 接口 + Depends 分页 + CORS。"""
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def main() -> None:
    print("== 1. CORS 预检请求 ==")
    r = client.options(
        "/todos",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    print("CORS 预检状态:", r.status_code, "allow-origin:", r.headers.get("access-control-allow-origin"))
    assert r.headers.get("access-control-allow-origin") == "http://localhost:5173"

    print("\n== 2. Depends 分页 ==")
    r = client.get("/todos?page=1&size=2")
    print("page=1 size=2:", len(r.json()), "条 —", [t["title"] for t in r.json()])
    assert len(r.json()) == 2

    r = client.get("/todos?page=2&size=2")
    print("page=2 size=2:", len(r.json()), "条 —", [t["title"] for t in r.json()])
    assert len(r.json()) == 1

    print("\n== 3. Depends 分页参数校验 ==")
    r = client.get("/todos?page=0")
    assert r.status_code == 400
    print("page=0 → 400:", r.json())

    print("\n== 4. response_model 过滤字段 ==")
    r = client.get("/todos/1")
    data = r.json()
    print("返回字段:", list(data.keys()))
    assert "author_id" not in data    # response_model TodoResponse 里没有 author_id，应被过滤
    assert "id" in data and "title" in data and "completed" in data

    print("\n== 5. PUT 全量更新 ==")
    r = client.put("/todos/1", json={"title": "已更新-进阶版", "completed": True})
    assert r.status_code == 200
    assert r.json()["completed"] is True
    print("PUT:", r.json())

    print("\n== 6. DELETE ==")
    r = client.delete("/todos/2")
    assert r.status_code == 204
    r = client.get("/todos/2")
    assert r.status_code == 404
    print("DELETE /todos/2 → 204，再查 → 404 正确")

    print("\n== 7. 统一异常：422 格式 ==")
    r = client.post("/todos", json={"title": ""})
    assert r.status_code == 422
    assert r.json()["code"] == 422
    print("422 统一格式:", r.json())

    print("\n全部断言通过：CORS、Depends 分页、response_model 过滤、PUT/DELETE、统一异常均正常")


if __name__ == "__main__":
    main()
