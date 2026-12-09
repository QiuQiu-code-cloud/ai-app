# _*_coding : utf-8 _*_
# @Time : 2026/12/8 12:46
# @Auther : 谢启超
# @File : 04_dic_sort
# @Project : ai-app
"""
字典按值排序**：`{"a": 3, "b": 1, "c": 2}` 按 value 从大到小排
"""
d = {"a": 3, "b": 1, "c": 2}
# sorted(..., key=..., reverse=True),三个关键参数
# 要排序的可迭代对象：这里是 d.items()，即一堆 (键, 值) 元组。
# key：指定排序依据。它接收一个函数，该函数作用于每个元素，返回一个用于比较的“排序键”。
# reverse=True：表示降序排列（从大到小）。
# 这里 lambda x: x[1] 是一个匿名函数,sorted会把d.items()每个元组依次传个x
# 排序的依据为每个元组的第二个元素（字典的值）
# x[0]表示key；x[1]表示value
# 当 x = ("a", 3) 时，x[1] 返回 3
# 当 x = ("b", 1) 时，x[1] 返回 1
# 当 x = ("c", 2) 时，x[1] 返回 2
sort_d = sorted(d.items(), key=lambda x: x[1], reverse=True)
