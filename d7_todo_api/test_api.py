"""用 FastAPI TestClient 实测 5 个接口的完整闭环，无需启动服务器。"""
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def main() -> None:
    print("== 1. GET /todos（初始列表）==")
    r = client.get("/todos")
    print(r.status_code, r.json())
    assert r.status_code == 200

    print("\n== 2. POST /todos（创建）==")
    r = client.post("/todos", json={"title": "测试任务-接口自测", "completed": False})
    print(r.status_code, r.json())
    assert r.status_code == 201
    new_id = r.json()["id"]

    print(f"\n== 3. GET /todos/{new_id}（查询单个）==")
    r = client.get(f"/todos/{new_id}")
    print(r.status_code, r.json())
    assert r.status_code == 200

    print(f"\n== 4. PUT /todos/{new_id}（更新）==")
    r = client.put(f"/todos/{new_id}", json={"title": "已更新-接口自测", "completed": True})
    print(r.status_code, r.json())
    assert r.status_code == 200 and r.json()["completed"] is True

    print("\n== 5. 异常分支测试 ==")
    r = client.get("/todos/99999")
    print("GET 不存在的 ID:", r.status_code, r.json())
    assert r.status_code == 404

    r = client.post("/todos", json={"title": "", "completed": False})
    print("POST 空标题（应 422）:", r.status_code)
    assert r.status_code == 422

    print(f"\n== 6. DELETE /todos/{new_id}（删除）==")
    r = client.delete(f"/todos/{new_id}")
    print(r.status_code, "响应体:", repr(r.text))
    assert r.status_code == 204

    r = client.get(f"/todos/{new_id}")
    print("删除后再查:", r.status_code)
    assert r.status_code == 404

    print("\n全部断言通过：5 个接口 + 404 + 422 异常分支均正常")


if __name__ == "__main__":
    main()
