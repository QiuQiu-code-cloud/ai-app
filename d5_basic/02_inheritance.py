# _*_coding : utf-8 _*_
# @Time : 2026/12/10 15:54
# @Auther : 谢启超
# @File : 02_inheritance_test
# @Project : ai-app
from dataclasses import dataclass


class Person:
    """父类"""
    def __init__(self, name:str, age: int):
        self.name = name
        self.age = age

    def introduce(self) -> str:
        return f"我是{self.name},今年{self.age}岁了"

    def __str__(self) -> str:
        return self.introduce()


class Student(Person):
    study = "学习AI应用"

    def __init__(self, name: str, age: int, school: str):
        super().__init__(name, age)
        self.school = school

    # 复写父类方法
    def introduce(self) -> str:
        return f"{super().introduce()},就读于{self.school}"


class Teacher(Person):
    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)
        self.subject = subject

    # 复写父类方法
    def introduce(self) -> str:
        return f"{super().introduce()},教学科目是{self.subject}"


@dataclass
class Todo:
    """dataclass 自动生成 __init__ / __repr__ / __eq__。"""
    title: str
    Done: bool = False


if __name__ == "__main__":
    person = [
        Student("小米", 22, "苏大"),
        Teacher("小秋", 28, "人工智能")
    ]

    for i in person:
        print(i)  # 多态：都调用各自的 introduce

    s = Student("小秋", 25, "苏大")
    # python自带的内置函数，用来存放实例属性的字典
    # 实例的 __dict__ 只存这个实例自己的属性（实例属性），绝对不存类属性。
    print(s.__dict__)
    print(isinstance(s, Person))
    print(isinstance(s, Student))

    t1 = Todo("写完 D5 练习")
    t2 = Todo("写完 D6 练习")
    print(t1)
    print("dataclass 自动实现相等比较:", t1 == t2)
