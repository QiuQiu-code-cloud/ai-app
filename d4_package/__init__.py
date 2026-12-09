# _*_coding : utf-8 _*_
# @Time : 2026/12/9 11:29
# @Auther : 谢启超
# @File : __init__.py
# @Project : ai-app
from .word_freq import read_file, purify_words, counter_word, STOPWORDS
__all__ = ['read_file', 'purify_words', 'counter_word', 'STOPWORDS']