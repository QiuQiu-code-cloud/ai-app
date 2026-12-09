---
tags: [anki-cards]
deck: AI应用开发
---

# Python 基础卡片库（D1–D4）

> 本文件由 Obsidian_to_Anki 插件扫描同步到 Anki。
> 格式：每张卡用 `START` / `END` 包裹，字段 `Front` / `Back` / `Tags`。
> 日记里的 ```anki 代码块只是阅读材料，不会被扫描。

## D1 · 环境与工具

START
Basic
Front: venv 的作用是什么？
Back: 让每个项目有独立的依赖目录，避免版本冲突和污染全局环境
Tags: D1 venv
END

START
Basic
Front: Windows 下创建和激活 venv 的命令？
Back: python -m venv .venv 创建；.\.venv\Scripts\Activate.ps1 激活
Tags: D1 venv
END

START
Basic
Front: PowerShell 禁止运行激活脚本时怎么解决？
Back: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned，然后重新激活
Tags: D1 venv
END

START
Basic
Front: git add / commit / push 三者的区别？
Back: add 把改动放进暂存区；commit 提交到本地仓库；push 推到远端
Tags: D1 git
END

START
Basic
Front: .venv 目录能提交到 Git 吗？为什么？
Back: 不能。里面是本机二进制和路径配置，换机器就失效且体积大；应该导出 requirements.txt 让别人还原
Tags: D1 git venv
END

START
Basic
Front: SSH key 配置的基本步骤？
Back: ssh-keygen 生成 → 把 .pub 内容加到 GitHub SSH keys → ssh -T git@github.com 验证
Tags: D1 git ssh
END

## D2 · 语法基础

START
Basic
Front: Python 里判断类型用什么？判断 None 呢？
Back: isinstance(x, 类型) 判类型；判 None 用 x is None，不要用 isinstance
Tags: D2 类型
END

START
Basic
Front: bool 是 int 的子类吗？举个反例
Back: 是。isinstance(True, int) 返回 True；要排除 bool 用 type(x) is int
Tags: D2 类型
END

START
Basic
Front: /、//、% 三个运算符分别是什么？
Back: / 真除法结果 float；// 整除向下取整；% 取余
Tags: D2 运算符
END

START
Basic
Front: range(1, 101) 包含 100 吗？为什么？
Back: 包含。range 左闭右开，右端点不含，所以写 101 才包含 100
Tags: D2 循环
END

START
Basic
Front: break 和 continue 的区别？
Back: break 跳出整个循环；continue 跳过本次迭代进入下一轮
Tags: D2 循环
END

START
Basic
Front: 函数没写 return 会返回什么？
Back: None
Tags: D2 函数
END

START
Basic
Front: Python 有自增运算符 count++ 吗？
Back: 没有，要写 count += 1
Tags: D2 语法
END

START
Basic
Front: f-string 的写法？
Back: f"{变量名}"，例如 f"年龄 {age}"，大括号里可以直接写表达式
Tags: D2 语法
END

START
Basic
Front: Python 用什么表示代码块？
Back: 缩进（4 个空格），不是花括号；缩进错误会报 IndentationError
Tags: D2 语法
END

## D3 · 数据结构

START
Basic
Front: list / tuple / dict / set 的核心区别？
Back: list 有序可变可重复；tuple 有序不可变；dict 有序且 key 唯一；set 无序自动去重
Tags: D3 容器
END

START
Basic
Front: 空集合怎么创建？{} 表示什么？
Back: 空集合用 set()；{} 是空字典
Tags: D3 set
END

START
Basic
Front: 单元素 tuple 为什么要加逗号？
Back: (1) 是 int，(1,) 才是 tuple；不加逗号会被当成带括号的表达式
Tags: D3 tuple
END

START
Basic
Front: list 作为函数参数时为什么会改到外部原列表？怎么避免？
Back: list 是可变对象，传的是引用。避免方式：传 lst.copy() 或 lst[:]
Tags: D3 list
END

START
Basic
Front: 切片 s[::-1] 是什么效果？
Back: 反转整个序列，步长 -1 表示从末尾往前取
Tags: D3 切片
END

START
Basic
Front: append 和 insert 的性能差异？
Back: append 只在末尾加 O(1)；insert 插入任意位置，后面元素整体后移 O(n)
Tags: D3 list
END

START
Basic
Front: 推导式什么时候该用、什么时候别用？
Back: 逻辑简单一行能说清就用；多层嵌套或多条件用普通 for 循环，可读性优先
Tags: D3 推导式
END

START
Basic
Front: json.dumps 的 ensure_ascii=False 有什么用？
Back: 让中文原样输出，不转成 \uXXXX 转义序列
Tags: D3 json
END

START
Basic
Front: 文件读写为什么必须写 encoding="utf-8"？
Back: Windows 默认编码可能是 GBK，不指定会导致中文读写乱码
Tags: D3 文件
END

START
Basic
Front: dict.get(key, default) 和 dict[key] 的区别？
Back: get 在 key 不存在时返回默认值不报错；dict[key] 不存在会抛 KeyError
Tags: D3 dict
END

START
Basic
Front: *args 和 **kwargs 分别接收什么？
Back: *args 接收任意位置参数组成 tuple；**kwargs 接收任意 key=value 参数组成 dict
Tags: D3 函数
END

START
Basic
Front: 用 set 去重会打乱顺序吗？要保序怎么办？
Back: 会打乱。保序可用 dict.fromkeys(lst) 转 list，或遍历 + set 记录已见元素
Tags: D3 set
END

## D4 · 模块化与异常

START
Basic
Front: import 有哪三种写法？
Back: import 模块；from 模块 import 函数；import 模块 as 别名
Tags: D4 import
END

START
Basic
Front: __name__ == "__main__" 是什么意思？
Back: 直接运行时 __name__ 是 "__main__"，被 import 时是文件名；用来区分脚本入口和模块
Tags: D4 模块
END

START
Basic
Front: Python 查找模块的顺序是什么？
Back: 当前目录 → venv 的 site-packages → 系统 Python Lib → sys.path 其余路径；排查失败先看 sys.path
Tags: D4 import
END

START
Basic
Front: ValueError、TypeError、FileNotFoundError 分别什么时候触发？
Back: ValueError 值不合法；TypeError 类型不匹配；FileNotFoundError 文件不存在
Tags: D4 异常
END

START
Basic
Front: try/except/else/finally 各自什么时候执行？
Back: try 正常执行；except 捕获异常时执行；else 仅 try 无异常时执行；finally 无论是否异常都执行
Tags: D4 异常
END

START
Basic
Front: raise 和 print 的区别？
Back: raise 主动抛出异常并中断程序；print 只输出信息不中断
Tags: D4 异常
END

START
Basic
Front: 为什么不要写裸 except:？
Back: 它会连 KeyboardInterrupt 和 SystemExit 一起吞掉，导致 Ctrl+C 无法中断程序
Tags: D4 异常
END

START
Basic
Front: pip freeze > requirements.txt 是做什么的？
Back: 导出当前环境所有包及版本；别人用 pip install -r requirements.txt 还原环境
Tags: D4 pip
END

START
Basic
Front: 怎么升级单个包？
Back: pip install --upgrade 包名，或简写 pip install -U 包名
Tags: D4 pip
END

START
Basic
Front: 为什么必须先激活 venv 再 pip install？
Back: 不激活会装到系统全局污染环境；激活后 pip 自动装进 venv 的 site-packages
Tags: D4 pip venv
END

START
Basic
Front: PyCharm 调试里 Step Over 和 Step Into 的区别？
Back: Step Over (F8) 执行当前行不进函数；Step Into (F7) 会进入函数内部
Tags: D4 调试
END

START
Basic
Front: 模块（Module）和包（Package）的关系？
Back: 模块是一个 .py 文件；包是包含 __init__.py 的文件夹，用来组织多个模块
Tags: D4 模块
END

START
Basic
Front: __init__.py 有什么用？
Back: 标记该文件夹是包；可以在里面写批量导入，简化外面的 from 包 import 写法
Tags: D4 模块
END
