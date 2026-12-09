# _*_coding : utf-8 _*_
# @Time : 2026/12/9 11:30
# @Auther : 谢启超
# @File : word_freq_test
# @Project : ai-app
import json
import re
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
    "who", "whom", "when", "where", "why", "how", "all", "am"
}


# 读取文件
def read_file(filepath: str) -> str:
    """读取文件内容，文件不存在时抛 FileNotFoundError"""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


# 提纯文字：把文档里的字符转小写 + 把除了英文单词的其他字符都去掉
#         过滤停用词
def purify_words(file: str, stopwords: set[str] | None = None) -> list[str]:
    word_list = re.findall(r"[a-z]+", file.lower())
    sw = stopwords if stopwords is not None else STOPWORDS
    return [word for word in word_list if word not in sw and len(word) > 2]


# 统计topN
def counter_word(filepath: str, top_n: int = 10) -> list[tuple[str, int]]:
    file = read_file(filepath)
    word_lst = purify_words(file)
    lst_tuple = Counter(word_lst)
    return lst_tuple.most_common(top_n)


# ========== 只在"直接运行本文件"时执行 ==========
if __name__ == "__main__":
    print(f"🔧 词频统计模块（__name__ = {__name__!r}）")
    print("本文件是工具模块，被 import 时不会输出上面这行。")
    print("要使用它，请 import d4_package 或 import d4_package.wordfreq")
