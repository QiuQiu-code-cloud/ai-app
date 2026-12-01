# _*_coding : utf-8 _*_
# @Time : 2026/12/1 13:08
# @Auther : 谢启超
# @File : hello
# @Project : ai-app
def greet(name: str) -> str:
    return f"hello,{name}!"

if __name__ == "__main__":
    print(greet("AI应用"))