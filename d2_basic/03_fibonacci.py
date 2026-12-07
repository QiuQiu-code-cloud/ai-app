# _*_coding : utf-8 _*_
# @Time : 2026/12/1 14:50
# @Auther : 谢启超
# @File : 03_fibonacci
# @Project : ai-app
def fib(n: int) -> int:
    if n < 1:
        raise ValueError("n必须大于等于1")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__== "__main__":
    print([fib(n) for n in range(1,11)])