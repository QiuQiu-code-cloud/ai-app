# d4_package/wordfreq.py
"""词频统计核心逻辑，只提供函数，不直接执行。

被 import 时不会运行任何代码；直接运行（python -m d4_package.wordfreq）
时执行测试代码。
"""
import re
from collections import Counter

STOPWORDS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "been",
    "being", "have", "has", "had", "do", "does", "did", "will",
    "would", "could", "should", "may", "might", "must", "can",
    "need", "to", "of", "in", "for", "on", "with", "at", "by",
    "from", "as", "into", "through", "and", "but", "or", "not",
    "that", "this", "these", "those", "it", "its", "i", "me",
    "my", "we", "our", "you", "your", "he", "him", "his", "she",
    "her", "they", "them", "their", "what", "which", "who"
}


def read_text(filepath: str) -> str:
    """读文件内容，文件不存在抛 FileNotFoundError。"""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def tokenize(text: str) -> list[str]:
    """把文本转成干净的小写单词列表。"""
    return re.findall(r"[a-z]+", text.lower())


def filter_stopwords(words: list[str], stopwords: set[str] | None = None) -> list[str]:
    """过滤停用词和短词。stopwords=None 时用默认 STOPWORDS。"""
    sw = stopwords if stopwords is not None else STOPWORDS
    return [w for w in words if w not in sw and len(w) > 2]


def count_words(filepath: str, top_n: int = 10) -> list[tuple[str, int]]:
    """一键统计 TopN，组合上面三个函数。"""
    text = read_text(filepath)
    words = tokenize(text)
    words = filter_stopwords(words)
    return Counter(words).most_common(top_n)


# ========== 只在"直接运行本文件"时执行 ==========
if __name__ == "__main__":
    print(f"🔧 词频统计模块（__name__ = {__name__!r}）")
    print("本文件是工具模块，被 import 时不会输出上面这行。")
    print("要使用它，请 import d4_package 或 import d4_package.wordfreq")
