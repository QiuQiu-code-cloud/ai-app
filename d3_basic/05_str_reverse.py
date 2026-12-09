# _*_coding : utf-8 _*_
# @Time : 2026/12/8 13:16
# @Auther : 谢启超
# @File : 05_str_reverse
# @Project : ai-app
"""
字符串反转**：`"Python"` → `"nohtyP"`，要求至少 3 种写法
"""
# 1.切片
str = "Python"
print(str[::-1])

# 2.reverse + json()
# reversed(str)返回一个反向迭代器（不是列表，也不是字符串）
# 因此需要使用join 是字符串的方法，它接收一个可迭代对象，把里面的元素取出用它的字符串（这里是“”）连接起来
print("".join(reversed(str)))

# 3.for循环
result = ""
for i in str:
    result = i + result
print(result)