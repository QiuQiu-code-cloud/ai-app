"""
D3 验收题：词频统计 Top10
运行：python d3_basic/02_word_freq_top10.py
"""

import re
import json
from collections import Counter

STOPWORDS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "been",
    "being", "have", "has", "had", "do", "does", "did", "will",
    "would", "could", "should", "may", "might", "must", "shall",
    "can", "need", "to", "of", "in", "for", "on", "with", "at",
    "by", "from", "as", "into", "through", "during", "before",
    "after", "above", "below", "between", "out", "off", "over",
    "under", "again", "further", "then", "once", "and", "but",
    "or", "nor", "not", "so", "yet", "both", "either", "neither",
    "each", "every", "all", "any", "few", "more", "most", "other",
    "some", "such", "no", "only", "own", "same", "than", "too",
    "very", "just", "that", "this", "these", "those", "i", "me",
    "my", "we", "our", "you", "your", "he", "him", "his", "she",
    "her", "it", "its", "they", "them", "their", "what", "which",
    "who", "whom", "when", "where", "why", "how", "am"
}


def count_words(filepath: str, top_n: int = 10) -> list[tuple[str, int]]:
    """读取文件 → 提取单词 → 过滤停用词 → 统计 → 返回 TopN"""
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # 转小写 + 正则提取纯字母单词（去掉标点和数字）
    words = re.findall(r"[a-z]+", text.lower())

    # 过滤：不在停用词里 + 长度 > 2（去掉 is/in/a 这类）
    words = [w for w in words if w not in STOPWORDS and len(w) > 2]

    freq = Counter(words)
    return freq.most_common(top_n)


def print_table(top10: list[tuple[str, int]]) -> None:
    """漂亮的表格输出"""
    print(f"{'排名':<4} {'单词':<15} {'次数':>6}")
    print("-" * 28)
    for i, (word, count) in enumerate(top10, 1):
        print(f"{i:<4} {word:<15} {count:>6}")


def save_json(top10: list[tuple[str, int]], output_path: str) -> None:
    """保存 JSON 结果"""
    result = [
        {"rank": i, "word": w, "count": c}
        for i, (w, c) in enumerate(top10, 1)
    ]
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    # 相对路径，在项目根目录运行即可
    top10 = count_words("d3_data/article.txt", top_n=10)
    print_table(top10)
    save_json(top10, "d3_data/top10_result.json")
    print("\n✅ 结果已保存到 d3_data/top10_result.json")
