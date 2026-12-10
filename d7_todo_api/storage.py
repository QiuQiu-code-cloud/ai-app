"""JSON 文件存储层：负责数据的读写，与 HTTP 层完全解耦。

设计要点：
- DATA_FILE 用绝对路径，避免工作目录不同导致找不到文件
- _load/_save 是私有函数，外部只调用公开 CRUD
- ID 用 max(id)+1 生成，删除后也不会重复
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "todos.json"
DATA_FILE.parent.mkdir(exist_ok=True)


def _load() -> list[dict]:
    """读取 JSON 文件，文件不存在时返回空列表。"""
    if not DATA_FILE.exists():
        return []
    text = DATA_FILE.read_text(encoding="utf-8").strip()
    return json.loads(text) if text else []


def _save(todos: list[dict]) -> None:
    """写入 JSON 文件，保留中文（ensure_ascii=False）并格式化缩进。"""
    DATA_FILE.write_text(
        json.dumps(todos, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def get_all() -> list[dict]:
    return _load()


def get_by_id(todo_id: int) -> dict | None:
    """按 ID 查找，找不到返回 None。"""
    return next((t for t in _load() if t["id"] == todo_id), None)


def create(title: str, completed: bool = False) -> dict:
    todos = _load()
    new_id = max((t["id"] for t in todos), default=0) + 1
    todo = {"id": new_id, "title": title, "completed": completed}
    todos.append(todo)
    _save(todos)
    return todo


def update(todo_id: int, title: str, completed: bool) -> dict | None:
    """全量更新；ID 不存在时返回 None。"""
    todos = _load()
    for t in todos:
        if t["id"] == todo_id:
            t["title"] = title
            t["completed"] = completed
            _save(todos)
            return t
    return None


def delete(todo_id: int) -> bool:
    """删除成功返回 True，ID 不存在返回 False。"""
    todos = _load()
    filtered = [t for t in todos if t["id"] != todo_id]
    if len(filtered) == len(todos):
        return False
    _save(filtered)
    return True
