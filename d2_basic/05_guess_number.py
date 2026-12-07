# _*_coding : utf-8 _*_
# @Time : 2026/12/1 15:18
# @Auther : 谢启超
# @File : 05_guess_number
# @Project : ai-app
# 随机 1–100，循环让用户猜，提示"大了/小了"，猜中输出次数并结束。可以再加"最多 7 次"的限制。

import random

guess = int(input("请猜测现在随机数是多少，请输入："))
count = 1

num = random.randint(1, 100)
while count < 8:
    if guess == num:
        print(f"猜对了，随机数是{num}，一共猜了{count}次！")
        break
    elif guess < num:
        print("猜小了")
    elif guess > num:
        print("猜大了")
    guess = int(input("再猜："))
    count += 1
