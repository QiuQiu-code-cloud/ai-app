# Markdown 编辑速查

## 0. 三条铁律

1. **符号 + 空格 + 内容**：`# 标题`、`- 列表`、`1. 有序`、`> 引用`，符号和内容之间必须有空格。
2. **空行分段**：不同块之间留一个空行，否则会被合并成同一段。
3. **图片用相对路径**：`assets/img/xxx.png`，不要写 `E:\...` 绝对路径，否则换电脑或推到 GitHub 全是裂图。

---

## 1. 标题

```markdown
# 一级标题（全文只用一个）
## 二级标题
### 三级标题
#### 四级标题
```

- `#` 后必须有空格。
- 不要跳级（`##` 后面直接上 `####`）。

## 2. 重点标注

| 效果 | 语法 | 说明 |
| --- | --- | --- |
| **加粗** | `**加粗**` | 最常用的重点标注 |
| *斜体* | `*斜体*` | 强调 |
| ***加粗斜体*** | `***文字***` | 强烈强调 |
| ~~删除线~~ | `~~文字~~` | 表示废弃 |
| `行内代码` | `` `代码` `` | 命令、变量名 |
| 高亮 | `==文字==` | 仅 Typora / Obsidian 支持，GitHub 不渲染 |

注意：`**` 内侧不能有空格，`** 重点**` 不生效。

## 3. 列表

```markdown
- 无序项
- 第二项
  - 缩进两个空格是子项

1. 有序项
2. 第二项
```

任务列表（GitHub、Obsidian、Typora 都支持）：

```markdown
- [ ] 待办
- [x] 已完成
```

## 4. 链接与图片

### 链接

```markdown
[链接文字](https://github.com)
[相对链接](./notes/day2.md)
```

### 图片

```markdown
![图片说明](assets/img/screenshot.png)
![图片说明](assets/img/screenshot.png "鼠标悬停显示的文字")
```

图片可点击跳转（外面套一层链接）：

```markdown
[![截图](assets/img/demo.png)](https://github.com/QiuQiu-code-cloud/ai-app)
```

### 控制图片大小（标准语法做不到，用 HTML）

```html
<img src="assets/img/demo.png" width="400" alt="截图">
<img src="assets/img/demo.png" width="60%" alt="截图">
```

### 路径规范

```
项目/
├── notes/
│   └── day2.md
└── assets/
    └── img/
        └── indent-error.png
```

- 图片统一放 `assets/img/`，文件名用英文小写 + 短横线。
- 路径不要有空格、中文。

## 5. 代码

行内代码用单反引号：`git push`。

多行代码用三个反引号，**后面标语言名才有高亮**：

````markdown
```python
def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```
````

常用语言标识：`python` `powershell` `bash` `javascript` `html` `json` `sql` `yaml` `diff`。

## 6. 表格

```markdown
| 命令 | 作用 | 备注 |
| --- | :---: | ---: |
| `git add .` | 加入暂存区 | 必用 |
| `git push` | 推送到远端 | 必用 |
```

- 第二行 `---` 是分隔行，**必须有**。
- `:---` 左对齐、`:---:` 居中、`---:` 右对齐。

## 7. 引用与提示块

```markdown
> 普通引用，用来放结论或摘录
>
> 第二段
```

GitHub / Obsidian 的提示块：

```markdown
> [!NOTE]
> 补充说明

> [!TIP]
> 小技巧

> [!IMPORTANT]
> 必读

> [!WARNING]
> 容易踩坑的地方

> [!CAUTION]
> 危险操作
```

## 8. 分割线、折叠、转义

```markdown
---           三个短横线 = 分割线

<details>
<summary>点击展开</summary>

被折叠的内容，适合放长答案。

</details>
```

想输出符号本身而不是语法，用反斜杠转义：`\*` `\_` `\#`。

## 9. 编辑器贴图配置

| 工具 | 直接 Ctrl+V 贴图 | 做法 |
| --- | --- | --- |
| Typora | 可以 | 偏好设置 → 图像 → 复制到 `./assets/img`，勾选相对路径 |
| Obsidian | 可以 | 默认支持，可配置附件目录 |
| VS Code | 不行 | 装 `Markdown Paste` 插件，`Ctrl+Alt+V` |
| PyCharm | 拖拽可用 | 把图片文件拖进编辑区，或手动存图后写路径 |
| GitHub 网页 | 可以 | issue/评论框里直接粘贴，自动上传 |

Typora 推荐配置：

1. 文件 → 偏好设置 → 图像
2. 「插入图片时」选 **复制到指定路径**，填 `./assets/img`
3. 勾选「优先使用相对路径」

## 10. 常见坑

| 现象 | 原因 |
| --- | --- |
| 标题没变大 | `#` 后没加空格 |
| 加粗不生效 | `**` 内侧有空格，或用了中文全角星号 |
| 列表黏在一起 | 列表前缺空行 |
| 表格不渲染 | 缺第二行分隔线 `| --- |` |
| 图片裂了 | 用了绝对路径，或图片没一起提交 |
| 代码没高亮 | 反引号后没写语言名 |
| 中文符号 | `，` `：` `（）` 全部要用英文半角 |

图片必须和 md 一起提交：

```powershell
git add .
git status      # 确认 assets/img 下的图片也在暂存区
git commit -m "docs: add markdown notes"
git push
```

## 11. 一页模板

````markdown
# D2 Python 语法基础

> **核心收获**：`range` 左闭右开，`range(n)` 走 n 次。

## 知识点

### 1. 斐波那契

| 写法 | 循环次数 | 返回值 |
| --- | --- | --- |
| `range(n)` | n | `a` |
| `range(n-1)` | n-1 | `b` |

```python
a, b = 0, 1
for _ in range(n):
    a, b = b, a + b
return a
```

### 2. 踩坑记录

- **IndentationError**：缩进必须精确 4 格，5 格会报错
- 截图：![缩进报错](../assets/img/indent-error.png)

> [!WARNING]
> 缩进混用 Tab 和空格时，编辑器看不出差别，务必打开空白字符显示。

## 明日计划

- [ ] list / dict
- [ ] 词频统计练习
````
