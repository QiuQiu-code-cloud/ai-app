---
tags: [anki-cards]
deck: AI应用开发
---

# D5 · 类与对象（卡片）

START
问答题
正面: self 是什么？为什么方法第一个参数要写 self？
背面: self 指当前实例；Python 调用 obj.method() 时会把 obj 自动作为第一个参数传入，所以定义时要留出 self
Tags: D5 oop
END

START
问答题
正面: __init__ 什么时候被调用？
背面: 创建实例时自动调用，用来初始化属性。严格说它是初始化方法而非构造函数：真正的构造函数 __new__ 先创建实例，__init__ 拿到已存在的实例（self）再填属性；日常俗称构造方法
Tags: D5 oop
END

START
问答题
正面: 实例属性和类属性的区别？
背面: 实例属性每个对象各一份；类属性所有实例共享，通过 类名.属性 访问
Tags: D5 oop
END

START
问答题
正面: 为什么可变对象不要写成类属性？
背面: 类属性只有一份，所有实例共享，往列表里 append 会影响全部对象
Tags: D5 oop
END

START
问答题
正面: 双下划线开头的属性（__balance）真的私有吗？
背面: 不是绝对私有，是名字改写（name mangling），外部仍可用 _类名__balance 访问，但应当视为私有
Tags: D5 oop
END

START
问答题
正面: @property 有什么用？
背面: 把方法变成只读属性，外部像访问字段一样读取，同时可在 getter 里做计算或校验
Tags: D5 oop
END

START
问答题
正面: __str__ 和 __repr__ 的区别？
背面: __str__ 给用户看（print、f-string）；__repr__ 给开发者看（调试、容器显示），理想是能还原对象
Tags: D5 oop
END

START
问答题
正面: 子类重写方法时怎么复用父类实现？
背面: 用 super().方法名(...)，例如 super().__init__(name, age)
Tags: D5 继承
END

START
问答题
正面: 子类写了 __init__ 但忘记调用 super().__init__() 会怎样？
背面: 父类属性不会初始化，访问时报 AttributeError
Tags: D5 继承
END

START
问答题
正面: 什么是多态？举个 Python 的例子
背面: 同一接口、不同实现。父类变量指向不同子类对象，调用同一方法得到各自结果，如 p.introduce()
Tags: D5 继承
END

START
问答题
正面: isinstance 判断继承关系时，子类实例算父类吗？
背面: 算。isinstance(Student 实例, Person) 返回 True，这也是 isinstance 优于 type(x) is 的原因
Tags: D5 类型
END

START
问答题
正面: @dataclass 自动生成哪些方法？
背面: __init__、__repr__、__eq__（可选生成 order），适合纯数据容器
Tags: D5 dataclass
END
