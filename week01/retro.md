# Week01 复盘（retro）

1. **本周学会了什么**
   - Python 基础类型与转换：`input()` 返回 `str`，计算前需 `int()/float()`；`/` 与 `//`、`%`、`**`、`*` 字符串重复；`=` 与 `==`。
   - 条件与异常：`if/elif/else` 互斥分支；`try/except/else` 捕获范围；`ValueError`（值不合法）与 `TypeError`（类型不支持）区别；`sys.exit(1)` 退出码语义。
   - 函数拆分：`parse_input / to_chinese / count_status / main`，入参校验、返回类型、docstring 与防御性检查。
   - GitHub 网页工作流：建仓、按路径建文件、README、Commit 记录；理解 Git 与 GitHub 区别、部署包版本号意义。
   - AI 四段式提问：背景+代码+现象+要求；AI 结论必须自己跑代码验证。

2. **卡在哪 / 本周主要错误**
   - 类型边界混淆：`split()` 后元素仍是字符串，曾直接 append 字符串导致后续比较全落“运行”；`dict[str:int]` 类型注解写错。
   - 异常覆盖：`main` 里 `except ValueError:` 固定文案覆盖了内层具体报错，改为 `as e: print(e)`。
   - 字典计数 `KeyError`：空字典直接 `+= 1`；改为预初始化或 `.get(k,0)+1`。
   - `raise` 字符串不合法：改为 `raise ValueError("包含非法状态码")`。
   - 输入字符：中文全角逗号导致 `int()` 失败；程序按设计拦截，需用英文逗号。
   - 手动网页上传曾粘贴旧版 day3 / 重复文件头，远端与本地不一致。

3. **下周要注意什么**
   - 第 2 周：列表、元组、字典、集合、循环、推导式；继续强化“先确认类型再操作”。
   - 写函数前先写 docstring 和返回类型；入口校验与关键转换防御性检查分清。
   - 每次提交前跑测试矩阵：正常、空、非数字、越界、全角标点；再核对 GitHub 文件为最新版。

4. **AI 帮我最多的是什么**
   - 用 traceback 最后一行和 `During handling...` 链定位异常来源；用四段式提问得到“为什么”而不是直接给代码。
   - 通过追问确认：`int(True)` 合法、`SystemExit` 不被 `except Exception` 捕获、`split().strip()` 不可链式。
   - 所有 AI 结论都通过小实验/运行结果验证后再采纳。

5. **哪段代码我还讲不清 / 需复写**
   - `count_status` 的 `enumerate` 中 `k` 未使用，后续简化为 `for v in status_list`。
   - 需无 AI 复写：`parse_input` 校验流程、`to_chinese` 映射、`main` 异常透传与占比计算。
   - 后续需补：Markdown 列表排版 README、项目周用分支/PR 与 Release tag。
