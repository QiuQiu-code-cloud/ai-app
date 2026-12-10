---
tags: [anki-cards]
deck: AI应用开发
---

# D6 · 虚拟环境与依赖管理实战（卡片）

START
问答题
正面: venv 的本质是什么？
背面: 一个包含独立 site-packages 的目录 + 激活脚本；激活后 PATH 指向它的 python/pip，装包只进这个目录，与其他项目隔离
Tags: D6 venv
END

START
问答题
正面: 怎么用代码判断当前是否在 venv 里？
背面: sys.prefix != sys.base_prefix；base_prefix 是全局 Python，激活 venv 后 sys.prefix 变成 .venv 目录
Tags: D6 venv
END

START
问答题
正面: requirements.txt 怎么生成、怎么用？
背面: 生成：pip freeze > requirements.txt；还原：pip install -r requirements.txt
Tags: D6 pip
END

START
问答题
正面: 版本说明符 ==、>=、~=、!= 分别是什么意思？
背面: == 精确锁定；>= 最低版本；~=1.4.2 表示 >=1.4.2 且 <1.5（兼容锁定）；!= 排除指定版本
Tags: D6 pip
END

START
问答题
正面: PowerShell 里 pip install requests>=2.0 为什么会报错？
背面: > 被 PowerShell 当成输出重定向；含 <>| 的参数要加引号：pip install "requests>=2.0"
Tags: D6 坑
END

START
问答题
正面: pip freeze 导出和只写直接依赖有什么区别？
背面: freeze 记录环境里全部包（含间接依赖）；只写直接依赖则子依赖由 pip 自动解析。小项目 freeze 够用
Tags: D6 pip
END

START
问答题
正面: pip show 的作用是什么？
背面: 查看某个包的版本、简介、它依赖谁（Requires）、被谁依赖（Required-by）
Tags: D6 pip
END

START
问答题
正面: pip list 里有包，运行却 ModuleNotFoundError，为什么？
背面: 当前解释器不是装包的那个环境（常见于 IDE 没选 .venv 解释器）；用 sys.executable 确认真身在跑哪个 Python
Tags: D6 坑
END

START
问答题
正面: .venv 要不要提交到 Git？
背面: 不要。体积大、平台相关、可随时用 requirements.txt 重建；写进 .gitignore，误提交用 git rm -r --cached .venv 移除
Tags: D6 git
END

START
问答题
正面: 换一台电脑如何完整还原项目环境？
背面: 装同版本 Python → git clone → python -m venv .venv → 激活 → pip install -r requirements.txt
Tags: D6 流程
END

START
问答题
正面: uv 和 poetry 是什么（一句话）？
背面: uv 是 Rust 写的极速 pip/venv 替代工具；poetry 是依赖管理+打包一体的工具。当前阶段 venv+pip 够用
Tags: D6 工具
END

START
问答题
正面: 忘了激活 venv 就 pip install 会怎样？
背面: 包装进全局 Python，污染全局环境；养成习惯：装包前先看提示符有没有 (.venv)
Tags: D6 坑
END
