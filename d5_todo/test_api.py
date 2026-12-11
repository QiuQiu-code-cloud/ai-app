"""TestClient 自测 D5 的三个接口 + 校验失败分支。"""
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def main() -> None:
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
