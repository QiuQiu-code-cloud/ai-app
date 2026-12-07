# _*_coding : utf-8 _*_
# @Time : 2026/12/1 13:52
# @Auther : 谢启超
# @File : od_even
# @Project : ai-app
num = int(input("请输入一个整数"))

if isinstance(num, int):
    print(f"{num}是偶数") if num % 2 == 0 else print(f"{num}是奇数")
else:
    print("你输入的不是整数")