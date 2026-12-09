# _*_coding : utf-8 _*_
# @Time : 2026/12/8 12:40
# @Auther : 谢启超
# @File : 03_remove_duplicates
# @Project : ai-app
"""
去重并保持原序
"""
lst = [3, 1, 2, 1, 3, 2, 4]
# 使用set()可以去重，但是顺序被改变了
seen = set(lst)
print(list(seen))
new_lst = []

for n in lst:
    if n not in new_lst:
        new_lst.append(n)
print(new_lst)