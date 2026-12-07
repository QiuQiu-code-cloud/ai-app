"""
D3 练手小题 1：去重保序 + 字典按值排序 + 字符串反转
运行：python d3_basic/01_practice.py
"""

# ===== 题目 1：去重保序 =====
# 把 [3, 1, 2, 1, 3, 2, 4] 变成 [3, 1, 2, 4]（保持原顺序）
lst = [3, 1, 2, 1, 3, 2, 4]

# 写法 1：集合 + 列表（推荐）
seen = set()
result = []
for x in lst:
    if x not in seen:
        seen.add(x)
        result.append(x)
print("去重保序:", result)   # [3, 1, 2, 4]

# 写法 2：dict.fromkeys（利用 dict key 去重 + 3.7+ 保序）
result2 = list(dict.fromkeys(lst))
print("去重保序(dict):", result2)

# ===== 题目 2：字典按值排序 =====
# 把 {"a": 3, "b": 1, "c": 2} 按 value 从大到小排
d = {"a": 3, "b": 1, "c": 2}
sorted_items = sorted(d.items(), key=lambda x: x[1], reverse=True)
print("按值排序:", sorted_items)   # [('a', 3), ('c', 2), ('b', 1)]

# ===== 题目 3：字符串反转 =====
s = "Python"
print("反转1(切片):", s[::-1])
print("反转2(reversed):", "".join(reversed(s)))

# for 循环写法
rev = ""
for ch in s:
    rev = ch + rev
print("反转3(for):", rev)
