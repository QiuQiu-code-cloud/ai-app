# d4_basic/02_exception_demo.py
"""异常处理练手：安全除法 + 文件读取。"""


def safe_divide(a: float, b: float) -> float | None:
    """除零不报错，返回 None。"""
    try:
        return a / b
    except ZeroDivisionError:
        print(f"⚠️ 不能 {a} / 0，返回 None")
        return None


def read_file_safe(filepath: str) -> str:
    """安全读文件：不存在则创建空文件。"""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"📝 文件不存在，创建空文件: {filepath}")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("")
        return ""


def parse_int_safe(s: str) -> int | None:
    """安全转整数：不是数字返回 None。"""
    try:
        return int(s)
    except ValueError:
        print(f"⚠️ '{s}' 不是合法整数")
        return None


if __name__ == "__main__":
    # 测试安全除法
    print("=== 安全除法 ===")
    print(safe_divide(10, 2))    # 5.0
    print(safe_divide(10, 0))    # None

    # 测试安全读文件
    print("\n=== 安全读文件 ===")
    content = read_file_safe("d4_basic/demo.txt")  # 不存在会自动创建
    print(f"文件内容: {content!r}")

    # 测试安全转整数
    print("\n=== 安全转整数 ===")
    print(parse_int_safe("42"))      # 42
    print(parse_int_safe("hello"))   # None
    print(parse_int_safe("3.14"))    # None（int() 不认小数）
