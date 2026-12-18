# _*_coding : utf-8 _*_
# @Time : 2026/12/16 18:04
# @Auther : 谢启超
# @File : storage
# @Project : ai-app
import json
from pathlib import Path

"""
对文件内容进行操作：增，删，改，查
"""

# __file__ 内置变量，代表storage.py的绝对路径y一个对象
# path(...)把字符串路径变成一个对象，可以使用/斜杠拼接路径，解决win(/)与Mach/Linu(\)不兼容
DATA_FILE = Path(__file__).parent.parent / "data" / "todos.json"
# 创建 data 文件夹，exist_ok=True表示 文件夹已存在不要报错
DATA_FILE.parent.mkdir(exist_ok=True)


# 读取文件的内容，转成python对象
def _load() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    # .read_text(): 读取整个文件内容为字符串
    # .strip(): 去掉首尾的空白字符（空格、换行、制表符）
    text = DATA_FILE.read_text(encoding="utf-8").strip()
    # 类似三元运算符，text不为空时，json.loads(text) 否则 []
    return json.loads(text) if text else []


def _save(todos: list[dict]) -> None:
    text = json.dumps(todos, ensure_ascii=False, indent=2)
    DATA_FILE.write_text(text, encoding="utf-8")


def get_all() -> list[dict]:
    return _load()


def get_by_id(todo_id: int) -> dict | None:
    todos = _load()
    item = next((i for i in todos if i["id"] == todo_id), None)
    return item


def create(title: str, completed: bool) -> dict:
    todos = _load()
    new_id = max((t["id"] for t in todos), default=0) + 1
    new_item = {"id": new_id, "title": title, "completed": completed}
    # 坑：把 append 的返回值赋给变量 a = a.append(e)
    todos.append(new_item)
    _save(todos)
    return new_item


def update(todo_id: int, title: str, completed: bool) -> dict | None:
    todos = _load()
    for i, t in enumerate(todos):
        if t["id"] == todo_id:
            t["title"] = title
            t["completed"] = completed
            _save(todos)
            return t
    return None


def delete(todo_id: int) -> bool:
    todos = _load()
    """
    方法一：
        for i, t in enumerate(todos):
        if t["id"] == todo_id:
            todos.pop(i)
            _save(todos)
            return True
        return False
    """
    filter_todos = [t for t in todos if t["id"] != todo_id]
    if len(filter_todos) == len(todos):
        return False
    _save(filter_todos)
    return True

