---
tags: [anki-cards]
deck: AI应用开发
---

# D4 · 函数进阶 + OOP + 模块化 + 异常（卡片）

START
问答题
正面: 默认参数为什么不能用可变对象（如 list/dict）当默认值？
背面: 可变对象只创建一次，所有调用共享同一个 → 意外污染。解决：用 None 当默认值，函数内再新建实例
Tags: D4 函数
END

START
问答题
正面: *args 和 **kwargs 分别接收什么？顺序有什么要求？
背面: *args 打包任意位置参数为 tuple；**kwargs 打包任意关键字参数为 dict。*args 必须在 **kwargs 前面
Tags: D4 函数
END

START
问答题
正面: 调用函数时 * 和 ** 解包是什么意思？
背面: *nums 把列表/元组解成位置参数；**person 把字典解成关键字参数。如 add(*[1,2]) 等价于 add(1,2)
Tags: D4 函数
END

START
问答题
正面: lambda 是什么？适合什么场景？
背面: 单行匿名函数，临时用一下就丢（如 sort 的 key、map/filter），复杂逻辑别用
Tags: D4 函数
END

START
问答题
正面: Python 类型注解（name: str → int）有什么作用？影响运行吗？
背面: 只是提示，不影响运行；对 IDE 补全、Pydantic、FastAPI 很重要（Pydantic 自动据此做校验）
Tags: D4 函数
END

START
问答题
正面: self 在类方法中代表什么？谁来传？
背面: self 是当前实例本身，调用方法时 Python 自动把它作为第一个参数传入，不用手动传
Tags: D4 OOP
END

START
问答题
正面: __init__ 是什么？什么时候被调用？是构造函数吗？
背面: 初始化方法，创建实例后自动调用、拿到已存在的 self 填属性；不是构造函数，真正的构造函数是 __new__（极少需重写）
Tags: D4 OOP
END

START
问答题
正面: 实例属性和类属性有什么区别？可变对象为什么别放类属性？
背面: 实例属性每个对象各一份（self.xxx）；类属性所有实例共享（类名.xxx）。可变对象（list/dict）放类属性会让所有实例共享同一个，意外污染
Tags: D4 OOP
END

START
问答题
正面: @property 装饰器有什么作用？setter 怎么写？
背面: 把方法变成只读属性，外部用 obj.balance 访问而不是 obj.balance()。写 @balance.setter def balance(self, v): 才能加 setter
Tags: D4 OOP
END

START
问答题
正面: __str__ 和 __repr__ 的区别？
背面: __str__ 给人看（print/f-string 时触发）；__repr__ 给开发者看（调试、列表显示、应能还原对象）
Tags: D4 OOP
END

START
问答题
正面: 子类的 __init__ 里为什么要调 super().__init__()？不调会怎样？
背面: super() 指父类，调 super().__init__(...) 先初始化父类的属性，再填子类独有属性。不调 → 父类属性不存在
Tags: D4 OOP
END

START
问答题
正面: 多态的前提是什么？
背面: 不同类重写同名方法（方法签名相同：参数数量和名字一致），同一调用根据对象类型执行不同实现
Tags: D4 OOP
END

START
问答题
正面: @dataclass 是什么？什么时候优先用？
背面: 自动生成 __init__/__repr__/__eq__ 的装饰器，纯数据容器（无业务逻辑）优先用，少写 20 行样板
Tags: D4 OOP
END

START
问答题
正面: import 时 Python 按什么顺序找模块？
背面: 内置模块 → 当前目录 → sys.path（含 venv site-packages）
Tags: D4 模块化
END

START
问答题
正面: __name__ == "__main__" 的作用？
背面: 让一个文件既能当脚本直接运行（__name__ 是 "__main__"），又能当模块被 import （__name__ 是模块名如 "mymodule"），避免 import 时执行不该跑的代码
Tags: D4 模块化
END

START
问答题
正面: try/except/else/finally 的执行顺序？
背面: try 正常执行 → 无异常走 else，有异常跳 except → 不管有没有异常都走 finally
Tags: D4 异常
END

START
问答题
正面: 为什么别用裸 except:？应该用什么？
背面: 裸 except 会吃掉 KeyboardInterrupt/Ctrl+C 和 SystemExit，程序没法正常终止。用 except Exception as e: 加日志，需要时加 raise
Tags: D4 异常
END

START
问答题
正面: with open(...) as f 为什么比手动 open/close 好？
背面: with 自动在退出块时调用 close（哪怕中间异常），确保资源释放；类似的还有文件、数据库连接、锁
Tags: D4 异常
END
