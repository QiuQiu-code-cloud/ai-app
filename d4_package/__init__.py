# d4_package/__init__.py
# 包的入口文件，标记这是一个包
# 可以是空文件，也可以写批量导出语句

from .wordfreq import read_text, tokenize, filter_stopwords, count_words, STOPWORDS

__all__ = ["read_text", "tokenize", "filter_stopwords", "count_words", "STOPWORDS"]
