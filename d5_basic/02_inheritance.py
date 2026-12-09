from dataclasses import dataclass


class Person:
    """父类。"""

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def introduce(self) -> str:
        return f"我是 {self.name}，{self.age} 岁"

    def __str__(self) -> str:
        return self.introduce()


class Student(Person):
    """子类：继承 Person，重写 introduce。"""

    def __init__(self, name: str, age: int, school: str):
        super().__init__(name, age)   # 先让父类初始化 name/age
        self.school = school

    def introduce(self) -> str:
        return f"{super().introduce()}，就读于 {self.school}"


class Teacher(Person):
    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self) -> str:
        return f"{super().introduce()}，教 {self.subject}"


@dataclass
class Todo:
    """dataclass 自动生成 __init__ / __repr__ / __eq__。"""
    title: str
    done: bool = False


if __name__ == "__main__":
    people = [
        Student("小秋", 25, "某某大学"),
        Teacher("老王", 40, "Python"),
    ]
    for p in people:
        print(p)               # 多态：都调用各自的 introduce

    s = Student("小秋", 25, "某某大学")
    print("是 Person 实例:", isinstance(s, Person))
    print("是 Student 实例:", isinstance(s, Student))
    print("实例属性字典:", s.__dict__)

    t1 = Todo("写完 D5 练习")
    t2 = Todo("写完 D5 练习")
    print(t1)
    print("dataclass 自动实现相等比较:", t1 == t2)
    t1.done = True
    print(t1)
