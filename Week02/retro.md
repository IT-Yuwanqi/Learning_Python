# Week02 复盘（retro）

1. **本周学会了什么**
   - 列表：增删改查、切片左闭右开、负索引、`sorted`/`sort`、`reverse`、混合类型排序限制、列表推导式映射与过滤。
   - 元组与集合：不可变、单元素逗号陷阱、`set` 去重、`{}` 与 `set()`、集合运算 `& | - ^`、list/tuple/set 对比与可索引性。
   - 字典：增删改查、`pop` 必须传键、`get` 安全取值、`keys/values/items`、默认遍历键、嵌套字典与两层 `KeyError`、`get(k,0)+1` 计数。
   - 循环：`range` 左闭右开、`while` 条件与边界、`enumerate(start=1)`、`break/continue`、嵌套循环 `break` 只作用当前层。
   - AI 对比：三元表达式无 `elif` 用 `else` 嵌套；过滤与映射的 `if` 位置区别；`set` 去重丢序 vs `for` 保序。

2. **卡在哪 / 本周主要错误**
   - `enumerate` 变量顺序反复写反，且 `for idx, codes` 覆盖外部列表导致后续遍历字符串。
   - `"WARNING"` 拼成 `"ERRPR"` 导致 `break` 不触发。
   - 字典空字典直接 `+=1` 报 `KeyError`；`get` 默认值写成键名、外层键套错。
   - `parse_input` 中 `reslut/result` 不一致、字符串 `i` 与整数 `num` 混用导致全报非法状态码、漏 `return`。
   - `to_chinese` 把 `2` 写成 `"允许"`；`count_status` 固定初始化输出 0 值键且漏返回。
   - 列表切片标签写错、`sorted/sort` 与 `reverse=True` 曾混淆。

3. **下周要注意什么**
   - 循环变量不要覆盖外部数据；`enumerate` 记住 `for idx, val`。
   - 字典计数统一 `d[k] = d.get(k, 0) + 1`；空字典不要直接 `+=1`。
   - 转换后用 `num` 判断范围、追加 `num`，不要混用原字符串 `i`。
   - 函数有类型注解就要 `return`；异常只抛不吞，`main` 统一捕获。
   - 推导式分支多时优先字典映射或普通 `for`，不要强行链式三元。

4. **AI 帮我最多的是什么**
   - 快速定位 `enumerate` 顺序和变量覆盖问题；
   - 对比 `for` / 推导式 / 字典映射、`set` / 保序去重的适用场景；
   - 提醒异常具体信息不要被外层覆盖、`print` 位置影响中间值输出。

5. **哪段代码我还讲不清 / 需复写**
   - 无 AI 复写：`parse_input` 校验流程、`count_status` 动态计数、`process_logs` 单循环 + `break/continue`。
   - 需继续巩固：嵌套字典安全取值、`dict.fromkeys()` 保序去重（后续补充）。
