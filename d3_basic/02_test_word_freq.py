# _*_coding : utf-8 _*_
# @Time : 2026/12/7 13:16
# @Auther : 谢启超
# @File : 01_test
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
def count_words(filepath: str, top_n: int = 10) -> list[tuple[str,int]]:
    # 读文件
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # 转小写 + 用正则提取纯单词（去掉标点）
    word_list = re.findall(r"[a-z]+", text.lower())
    word_list = [word for word in word_list if word not in STOPWORDS and len(word) > 2]
    word_dict = Counter(word_list)
    print(word_dict)
    # Counter的方法：返回出现次数最多的前 N 个元素，结果是一个列表，
    # 元素是 (值, 次数) 的元组，按次数从高到低排序
    print(word_dict.most_common(10))
    return word_dict.most_common(10)



if __name__ == "__main__":
    top10 = count_words(r"E:\pyCharm_python_projs\ai-app\d3_data\article.txt")

    # {'排名':<4}：把字符串 '排名' 按宽度 4 格式化。
    # <4 向左对齐，总宽度至少4字符，不够用空格补在右边
    # >5 向右对齐，总数宽度至少5字符，不够空格补在左边
    print(f"{'排名':<4}{'单词':<15}{'次数':>5}")
    print("-" * 28)
    for i, (word, count) in enumerate(top10, 1):
        print(f"{i:<4}{word:<15}{count:>5}")

    # 存JSON
    result = [{"rank": i, "word": w, "count": c} for i, (w, c) in enumerate(top10, 1)]
    with open(r"E:\pyCharm_python_projs\ai-app\d3_data\top10_result1.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print("结果已保存到 d3_data/top10_result1.json")
