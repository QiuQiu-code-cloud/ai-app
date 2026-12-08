# d4_basic/01_run_freq.py
"""演示 import d4_package 调用词频统计。

运行方式：
    python d4_basic/01_run_freq.py          # 默认 Top10
    python d4_basic/01_run_freq.py 5        # 指定 Top5
"""
import sys
import os
import json

# 把 ai-app 根目录加进 sys.path，这样才能 import 同级的 d4_package
# 因为 d4_package 在 ai-app/ 下，而我们是从 d4_basic/ 运行的
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from d4_package import count_words  # noqa: E402 (import 放在 sys.path 修改之后)


def main():
    # 路径相对于 ai-app 根目录
    filepath = os.path.join(ROOT, "d3_data", "article.txt")
    top_n = int(sys.argv[1]) if len(sys.argv) > 1 else 10

    print(f"📄 统计文件: {filepath}")
    print(f"🏆 Top {top_n}\n")

    try:
        result = count_words(filepath, top_n=top_n)
    except FileNotFoundError:
        print(f"❌ 文件不存在: {filepath}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 出错了: {e}")
        sys.exit(1)

    # 表格输出
    print(f"{'排名':<4} {'单词':<15} {'次数':>6}")
    print("-" * 28)
    for i, (word, count) in enumerate(result, 1):
        print(f"{i:<4} {word:<15} {count:>6}")

    # 保存 JSON
    out_path = os.path.join(ROOT, "d3_data", "top10_result_v2.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(
            [{"rank": i, "word": w, "count": c} for i, (w, c) in enumerate(result, 1)],
            f, ensure_ascii=False, indent=2
        )
    print(f"\n✅ 结果已保存到 {out_path}")


if __name__ == "__main__":
    main()
