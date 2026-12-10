"""检查当前 Python 环境身份：是不是在 venv 里？装了哪些包？"""
import sys
from importlib import metadata


def main() -> None:
    print("Python 版本:", sys.version.split()[0])
    print("正在使用的解释器:", sys.executable)
    print("sys.prefix     :", sys.prefix)
    print("sys.base_prefix:", sys.base_prefix)

    in_venv = sys.prefix != sys.base_prefix
    print("在虚拟环境中    :", in_venv)
    if not in_venv:
        print("!! 警告：当前用的是全局 Python，不是 .venv。先激活再运行本脚本。")

    dists = sorted(metadata.distributions(), key=lambda d: d.metadata["Name"].lower())
    print(f"\n已安装 {len(dists)} 个包（前 8 个）：")
    for d in dists[:8]:
        print(f"  {d.metadata['Name']}=={d.version}")
    if len(dists) > 8:
        print(f"  ... 还有 {len(dists) - 8} 个，用 pip list 查看全部")


if __name__ == "__main__":
    main()
