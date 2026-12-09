---
tags: [anki-cards]
deck: AI应用开发
---

# Python 基础卡片库（D1–D4）

> 本文件由 Obsidian_to_Anki 插件扫描同步到 Anki。
> 格式：每张卡用 `START` / `END` 包裹，第二行是 Anki 笔记类型（本机为 `问答题`），字段 `正面` / `背面` / `Tags`。
> 日记里的 ```anki 代码块只是阅读材料，不会被扫描。

## D1 · 环境与工具

START
问答题
正面: venv 的作用是什么？
背面: 让每个项目有独立的依赖目录，避免版本冲突和污染全局环境
Tags: D1 venv
<!--ID: 1796800045149-->
END

START
问答题
正面: Windows 下创建和激活 venv 的命令？
背面: python -m venv .venv 创建；.\.venv\Scripts\Activate.ps1 激活
Tags: D1 venv
<!--ID: 1796799630217-->
END

START
问答题
正面: PowerShell 禁止运行激活脚本时怎么解决？
背面: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned，然后重新激活
Tags: D1 venv
<!--ID: 1796799630243-->
END

START
问答题
正面: git add / commit / push 三者的区别？
背面: add 把改动放进暂存区；commit 提交到本地仓库；push 推到远端
Tags: D1 git
<!--ID: 1796799630267-->
END

START
问答题
正面: .venv 目录能提交到 Git 吗？为什么？
背面: 不能。里面是本机二进制和路径配置，换机器就失效且体积大；应该导出 requirements.txt 让别人还原
Tags: D1 git venv
<!--ID: 1796799630300-->
END

START
问答题
正面: SSH key 配置的基本步骤？
背面: ssh-keygen 生成 → 把 .pub 内容加到 GitHub SSH keys → ssh -T git@github.com 验证
Tags: D1 git ssh
<!--ID: 1796800045258-->
END

## D2 · 语法基础

START
问答题
正面: Python 里判断类型用什么？判断 None 呢？
背面: isinstance(x, 类型) 判类型；判 None 用 x is None，不要用 isinstance
Tags: D2 类型
<!--ID: 1796799630331-->
END

START
问答题
正面: bool 是 int 的子类吗？举个反例
背面: 是。isinstance(True, int) 返回 True；要排除 bool 用 type(x) is int
Tags: D2 类型
<!--ID: 1796800045325-->
END

START
问答题
正面: /、//、% 三个运算符分别是什么？
背面: / 真除法结果 float；// 整除向下取整；% 取余
Tags: D2 运算符
<!--ID: 1796799630362-->
END

START
问答题
正面: range(1, 101) 包含 100 吗？为什么？
背面: 包含。range 左闭右开，右端点不含，所以写 101 才包含 100
Tags: D2 循环
<!--ID: 1796800045392-->
END

START
问答题
正面: break 和 continue 的区别？
背面: break 跳出整个循环；continue 跳过本次迭代进入下一轮
Tags: D2 循环
<!--ID: 1796800045476-->
END

START
问答题
正面: 函数没写 return 会返回什么？
背面: None
Tags: D2 函数
<!--ID: 1796800045541-->
END

START
问答题
正面: Python 有自增运算符 count++ 吗？
背面: 没有，要写 count += 1
Tags: D2 语法
<!--ID: 1796800045598-->
END

START
问答题
正面: f-string 的写法？
背面: f"{变量名}"，例如 f"年龄 {age}"，大括号里可以直接写表达式
Tags: D2 语法
<!--ID: 1796800045659-->
END

START
问答题
正面: Python 用什么表示代码块？
背面: 缩进（4 个空格），不是花括号；缩进错误会报 IndentationError
Tags: D2 语法
<!--ID: 1796799630403-->
END

## D3 · 数据结构

START
问答题
正面: list / tuple / dict / set 的核心区别？
背面: list 有序可变可重复；tuple 有序不可变；dict 有序且 key 唯一；set 无序自动去重
Tags: D3 容器
<!--ID: 1796799630425-->
END

START
问答题
正面: 空集合怎么创建？{} 表示什么？
背面: 空集合用 set()；{} 是空字典
Tags: D3 set
<!--ID: 1796799630444-->
END

START
问答题
正面: 单元素 tuple 为什么要加逗号？
背面: (1) 是 int，(1,) 才是 tuple；不加逗号会被当成带括号的表达式
Tags: D3 tuple
<!--ID: 1796800045725-->
END

START
问答题
正面: list 作为函数参数时为什么会改到外部原列表？怎么避免？
背面: list 是可变对象，传的是引用。避免方式：传 lst.copy() 或 lst[:]
Tags: D3 list
<!--ID: 1796799630489-->
END

START
问答题
正面: 切片 s[::-1] 是什么效果？
背面: 反转整个序列，步长 -1 表示从末尾往前取
Tags: D3 切片
<!--ID: 1796799630506-->
END

START
问答题
正面: append 和 insert 的性能差异？
背面: append 只在末尾加 O(1)；insert 插入任意位置，后面元素整体后移 O(n)
Tags: D3 list
<!--ID: 1796799630540-->
END

START
问答题
正面: 推导式什么时候该用、什么时候别用？
背面: 逻辑简单一行能说清就用；多层嵌套或多条件用普通 for 循环，可读性优先
Tags: D3 推导式
<!--ID: 1796799630573-->
END

START
问答题
正面: json.dumps 的 ensure_ascii=False 有什么用？
背面: 让中文原样输出，不转成 \uXXXX 转义序列
Tags: D3 json
<!--ID: 1796800045790-->
END

START
问答题
正面: 文件读写为什么必须写 encoding="utf-8"？
背面: Windows 默认编码可能是 GBK，不指定会导致中文读写乱码
Tags: D3 文件
<!--ID: 1796799630623-->
END

START
问答题
正面: dict.get(key, default) 和 dict[key] 的区别？
背面: get 在 key 不存在时返回默认值不报错；dict[key] 不存在会抛 KeyError
Tags: D3 dict
<!--ID: 1796800045855-->
END

START
问答题
正面: *args 和 **kwargs 分别接收什么？
背面: *args 接收任意位置参数组成 tuple；**kwargs 接收任意 key=value 参数组成 dict
Tags: D3 函数
<!--ID: 1796800045922-->
END

START
问答题
正面: 用 set 去重会打乱顺序吗？要保序怎么办？
背面: 会打乱。保序可用 dict.fromkeys(lst) 转 list，或遍历 + set 记录已见元素
Tags: D3 set
<!--ID: 1796799630672-->
END

## D4 · 模块化与异常

START
问答题
正面: import 有哪三种写法？
背面: import 模块；from 模块 import 函数；import 模块 as 别名
Tags: D4 import
<!--ID: 1796799630691-->
END

START
问答题
正面: __name__ == "__main__" 是什么意思？
背面: 直接运行时 __name__ 是 "__main__"，被 import 时是文件名；用来区分脚本入口和模块
Tags: D4 模块
<!--ID: 1796799630723-->
END

START
问答题
正面: Python 查找模块的顺序是什么？
背面: 当前目录 → venv 的 site-packages → 系统 Python Lib → sys.path 其余路径；排查失败先看 sys.path
Tags: D4 import
<!--ID: 1796799630757-->
END

START
问答题
正面: ValueError、TypeError、FileNotFoundError 分别什么时候触发？
背面: ValueError 值不合法；TypeError 类型不匹配；FileNotFoundError 文件不存在
Tags: D4 异常
<!--ID: 1796799630790-->
END

START
问答题
正面: try/except/else/finally 各自什么时候执行？
背面: try 正常执行；except 捕获异常时执行；else 仅 try 无异常时执行；finally 无论是否异常都执行
Tags: D4 异常
<!--ID: 1796799630824-->
END

START
问答题
正面: raise 和 print 的区别？
背面: raise 主动抛出异常并中断程序；print 只输出信息不中断
Tags: D4 异常
<!--ID: 1796799630856-->
END

START
问答题
正面: 为什么不要写裸 except:？
背面: 它会连 KeyboardInterrupt 和 SystemExit 一起吞掉，导致 Ctrl+C 无法中断程序
Tags: D4 异常
<!--ID: 1796799630873-->
END

START
问答题
正面: pip freeze > requirements.txt 是做什么的？
背面: 导出当前环境所有包及版本；别人用 pip install -r requirements.txt 还原环境
Tags: D4 pip
<!--ID: 1796799630891-->
END

START
问答题
正面: 怎么升级单个包？
背面: pip install --upgrade 包名，或简写 pip install -U 包名
Tags: D4 pip
<!--ID: 1796799630909-->
END

START
问答题
正面: 为什么必须先激活 venv 再 pip install？
背面: 不激活会装到系统全局污染环境；激活后 pip 自动装进 venv 的 site-packages
Tags: D4 pip venv
<!--ID: 1796799630928-->
END

START
问答题
正面: PyCharm 调试里 Step Over 和 Step Into 的区别？
背面: Step Over (F8) 执行当前行不进函数；Step Into (F7) 会进入函数内部
Tags: D4 调试
<!--ID: 1796799630948-->
END

START
问答题
正面: 模块（Module）和包（Package）的关系？
背面: 模块是一个 .py 文件；包是包含 __init__.py 的文件夹，用来组织多个模块
Tags: D4 模块
<!--ID: 1796799630967-->
END

START
问答题
正面: __init__.py 有什么用？
背面: 标记该文件夹是包；可以在里面写批量导入，简化外面的 from 包 import 写法
Tags: D4 模块
<!--ID: 1796799630986-->
END
