"""版本说明符演示：解析版本号、实现极简的 ==/>=/</ 匹配。"""
from importlib import metadata


def parse_version(v: str) -> tuple:
    """把 '2.32.3' 解析成 (2, 32, 3)，用于演示比较原理。"""
    parts = []
    for piece in v.split("."):
        num = "".join(ch for ch in piece if ch.isdigit())
        parts.append(int(num) if num else 0)
    return tuple(parts)


def satisfies(version: str, spec: str) -> bool:
    """极简版说明符匹配，支持 ==、>=、<。真实项目请用 packaging.specifiers。"""
    if spec.startswith("=="):
        return parse_version(version) == parse_version(spec[2:])
    if spec.startswith(">="):
        return parse_version(version) >= parse_version(spec[2:])
    if spec.startswith("<"):
        return parse_version(version) < parse_version(spec[1:])
    raise ValueError(f"暂不支持说明符: {spec}")


def main() -> None:
    try:
        v = metadata.version("requests")
    except metadata.PackageNotFoundError:
        print("requests 未安装。请激活 .venv 后执行: pip install requests")
        return

    print(f"requests 当前版本: {v}")
    print("说明符匹配结果：")
    for spec in ["==2.31.0", ">=2.0.0", "<99.0"]:
        print(f"  {spec:12} -> {satisfies(v, spec)}")

    print("\n版本比较原理：逐段转成整数比大小")
    print("  (2, 31, 0) < (2, 32, 0) ?", parse_version("2.31.0") < parse_version("2.32.0"))


if __name__ == "__main__":
    main()
