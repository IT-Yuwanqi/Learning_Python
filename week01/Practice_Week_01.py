# -*- coding: utf-8 -*-
"""
@file        : Practice_Week_01.py
@date        : 2026/12/20 20:33
@author      : wanqi.yu1
@email       : 2395512467@qq.com
@description : Week01 练习题：类型/运算符/条件/异常/函数
"""
import sys
from unittest import result

'''
题目1: 工单数量安全转换
要求:
1. 输入工单计划数量（字符串）。
2. 转 int，失败捕获 ValueError，提示“计划数量必须是整数”，程序不崩溃。
3. 成功后校验数量 > 0，否则提示“计划数量必须大于0”。
4. 打印转换前后 type() 与最终数量。
验收: 100 正常；abc 提示非整数；0/-5 提示必须大于0；程序不崩溃。
提示: 区分“转换失败”和“业务范围不合法”；不要用 isdigit() 代替 try/except。
'''
#代码区
# number = input("请输入工单计划数量:")
# try:
#     plan_qty = int(number)
# except ValueError:
#     print("计划数量必须是整数")
#     sys.exit(1)
# if plan_qty <= 0:
#     print(f"计划数量必须大于0,当前计划数量为:{plan_qty}")
#     sys.exit(1)
# else:
#     print(f"转换前类型为:{type(number)}，转换后类型为:{type(plan_qty)},最终计划数量为:{plan_qty}")

'''
题目2: 整除、取余与防除零
要求:
1. 输入总产量和每箱数量，转 int。
2. 输出完整箱数(//)和剩余零头(%)。
3. 演示一个 ** 表达式并打印表达式与结果。
4. 每箱数量为 0 时提示“每箱数量不能为0”，不崩溃。
验收: 105 和 20 -> 5箱余5；10 和 0 -> 明确提示不崩溃；能口述 /、//、%、** 区别。
提示: / 返回浮点，// 向下取整；除零可条件判断或 try/except ZeroDivisionError。
'''
#代码区

# total_num = input("请输入总产量:")
# single_num = input("请输入每箱数量:")
# try:
#     total_num = int(total_num)
# except ValueError:
#     print("输入的数据类型不对")
#     sys.exit(1)
#
# try:
#     single_num = int(single_num)
# except ValueError:
#     print("输入的数据类型不对")
#     sys.exit(1)
# if single_num == 0:
#     print("每箱数量不能为0")
# else:
#     print(f"完整箱数为:{total_num//single_num},剩余数量是:{total_num%single_num},剩余零头为:{round((total_num%single_num)/single_num * 100,1)}%")
#
# print(f"表达式2**2的结果是:{2**2}")

'''
题目3: 设备状态与温度判断
要求:
1. 输入设备编号、状态码、温度。
2. 状态码转 int，温度转 float；转换失败分别提示并停止后续逻辑。
3. 规则: 0=关机，1=空闲，2且温度>80=运行高温报警，2且温度<=80=运行温度正常，其他=未知。
4. 用 if/elif/else 互斥实现。
验收: 0/20、1/20、2/90、2/70、9/20 正确；2/ABC、ABC/20 提示明确不崩溃。
提示: 转换失败后不能继续比较；非法状态用 else 兜底，不用 not status == 2。
'''
#代码区
# device_no = input("请输入设备编号:")
# status_no = input("请输入设备状态码,0=关机,1=空闲,2=运行,请在这里输入:")
# device_temp = input("请输入设备当前温度:")
#
# try:
#     status_no = int(status_no)
# except ValueError:
#     print("状态码必须是整数")
#     sys.exit(1)
#
# try:
#     device_temp = float(device_temp)
# except ValueError:
#     print("温度必须是数字")
#     sys.exit(1)
#
# if status_no == 0:
#     print(f"设备:{device_no} 当前状态:关机")
# elif status_no == 1:
#     print(f"设备:{device_no} 当前状态:空闲")
# elif status_no == 2:
#     if device_temp > 80:
#         print(f"设备:{device_no} 当前状态:运行，高温报警")
#     else:
#         print(f"设备:{device_no} 当前状态:运行，温度正常")
# else:
#     print(f"设备:{device_no} 当前状态:未知")



'''
题目4: 逻辑运算符与优先级
要求:
1. 输入状态码、是否点检完成(y/n)、是否有工单(y/n)。
2. 定义“可生产”: 状态为2 且 点检完成 且 (有工单 或 紧急放行为真)。
3. 分别打印子条件与最终结果。
4. 再写一个混合 and/or 表达式，用括号说明优先级差异。
验收: 测试 2/y/y、2/n/y、2/y/n 等输出符合逻辑；能说明 and 高于 or。
提示: or 两边必须是条件表达式；混合时加括号；不要写 status == 0 or 1。
'''
#代码区
# status_code = input("请输入状态码:")
# is_complete = input("请输入是否点检完成,y/n y=完成,n=未完成:")
# is_have_order = input("请输入是否有工单,y/n y=完成,n=未完成:")
# urgent = input("请输入是否紧急放行,y/n y=完成,n=未完成:")
#
# try:
#     status_code = int(status_code)
# except ValueError:
#     print("状态码必须是整数")
#     sys.exit(1)
# is_running = status_code == 2
# is_checked = is_complete == 'y'
# has_order = is_have_order == 'y'
# is_urgent = urgent == 'y'
#
# print(f"状态码是运行:{is_running}")
# print(f"是否点检完成:{is_checked}")
# print(f"是否有工单:{has_order}")
# print(f"是否紧急放行:{is_urgent}")
#
# can_produce = is_running and is_checked and (has_order or is_urgent)
# if can_produce == True:
#     print("可以生产")
# else:
#     print("不满足生产条件")
#
#
# a = True
# b = False
# c = False
#
# print(a and b) #False 因为and只要有一边不为真 就不为真
# print(b and c) #False 两个都是False 所以返回False
# print(a and c) #与a and b相同
# print(a or b) #True or是只要有一个为真 就为真
#
# print(a and b or c) #False 不使用括号分离的话 and优先级更高 所以会先计算 a and b 得出False 再计算False和c的结果 两个都是False得False
# print(a or b and c) #True 因为and优先级更高 先计算 b and c 得出False 再计算 a or False or只要有一边为真 结果就为真 True
# print(a and (b or c))#False 使用了括号 先计算括号 输出是False 再用a和False计算


'''
题目5: 字符串与数字比较陷阱
要求:
1. 输入两个值。
2. 演示不转换直接 ==、!=。
3. 转 int 后再 ==、>。
4. 打印 type() 与 isinstance(x, int) 结果。
5. 注释说明为什么 1 == "1" 为 False，以及 True 与 1 的关系。
验收: 输入 8 和 8、8 和 "8" 能看出差异；能口述 input() 返回字符串、bool 是 int 子类。
提示: isinstance(True, int) 为 True；= 是赋值，== 是比较。
'''
#代码区
# number_1 = input("请输入要比较的第一个值:")
# number_2 = input('请输入要比较的第二个值:')
#
# #转换前
# print(number_1 == number_2)
# print(number_1 != number_2)
#
# #转换后 使用try捕获异常
# try:
#     number_1 = int(number_1)
# except ValueError:
#     print("输入的值无法转换为整数，请确认输入的信息")
#     sys.exit(1)
# try:
#     number_2 = int(number_2)
# except ValueError:
#     print("输入的值无法转换为整数，请确认输入的信息")
#     sys.exit(1)
#
# print(number_1 == number_2)
# print(number_1 > number_2)
#
# print(type(number_1),isinstance(number_1,int))


'''
1 == '1'为False的原因是由于在Python中 带有引号的数据都是字符串类型 而1是整数类型
在对比时 两个对象的类型不一致 所以返回False 
True与1是相等的 这是因为在Python中 布尔类型是int的子类 True表示1 False表示0
转换的原因是由于在Python中 input函数获取的值默认为字符串类型 而如果需要进行数学计算 必须要使用int或者float函数进行转换

'''

'''
题目6: 通用转换函数 (ValueError + TypeError)
要求:
1. 定义两个函数：
   - to_int(value, field_name) -> int
   - to_float(value, field_name) -> float
   两个函数都必须带 docstring，说明参数和返回值。
2. 函数内部同时捕获 ValueError 和 TypeError：
   - 转换失败时不要只打印，而是抛出带字段名的异常信息（如：f"{field_name}必须是整数"）；
   - 异常信息要能看出是哪个字段出错。
3. 写一个 main() 进行测试，测试值至少包含：
   - "12"（字符串整数）
   - "12.5"（字符串小数；测试 to_int 时应失败，测试 to_float 应成功）
   - "abc"（内容非法，触发 ValueError）
   - None（类型不支持，触发 TypeError）
   - True（布尔值，测试 int(True) 结果）
4. 在注释中说明：
   - int(True) 为什么不报错；
   - ValueError 和 TypeError 分别代表什么；
   - 为什么不能写 except Exception: pass 把异常吞掉。
5. main 中每个测试用 try/except 捕获并打印“字段名 + 具体错误信息”，保证程序不崩溃、退出码0。

验收:
- None 触发类型问题，异常信息包含字段名；
- "abc" 触发值问题，异常信息包含字段名；
- True 传入 to_int 返回 1，不抛错；
- "12.5" 传入 to_int 抛 ValueError，传入 to_float 返回 12.5；
- 所有异常被 main 捕获，程序不出现红色 traceback。

提示:
- 可写：except (ValueError, TypeError) as e: 再 raise ValueError(f"{field_name}转换失败: {e}") from e；
- 不要在函数里 sys.exit，函数只负责抛异常；
- bool 是 int 子类，int(True) == 1，int(False) == 0；
- 可加辅助测试打印返回值与 type()。
'''
#代码区

# def to_int(value, field_name):
#     '''
#     value:要转换的值
#     field_name:要转换的字段名称
#     :return: 返回一个int变量
#     '''
#
#     try:
#         reslut = int(value)
#         return reslut
#     except (ValueError,TypeError) as e:
#         raise ValueError(f"{field_name}必须是整数") from e
#
#
# def to_float(value, field_name):
#     '''
#     value:要转换的值
#     field_name:要转换的字段名称
#     :return: 返回一个float变量
#     '''
#     try:
#         reslut = float(value)
#         return reslut
#     except (ValueError, TypeError) as e:
#         raise ValueError(f"{field_name}必须是数字") from e
#
# def main():
#     test_cases = ["12", "12.5", "abc", None, True]
#
#     for value in test_cases:
#         print(f"\n测试值: {value!r} (类型: {type(value).__name__})")
#
#         try:
#             int_res = to_int(value, "数量")
#             print(f"to_int 结果: {int_res} (类型: {type(int_res).__name__})")
#         except (ValueError, TypeError) as e:
#             print(f"to_int 异常: {e}")
#
#         try:
#             float_res = to_float(value, "温度")
#             print(f"to_float 结果: {float_res} (类型: {type(float_res).__name__})")
#         except (ValueError, TypeError) as e:
#             print(f"to_float 异常: {e}")
#
#
# if __name__ == "__main__":
#     main()


'''
   - int(True) 为什么不报错；
   因为True是布尔类型 而布尔类型是int类型的子类 True表示1 Fasle表示0
   - ValueError 和 TypeError 分别代表什么；
   ValueError表示值错误 一般是由于值无法转换 例如ABC这种使用int或者float函数转换 而TypeError是类型错误
   例如 传入的类型是None的时候 会抛出TypeError
   - 为什么不能写 except Exception: pass 把异常吞掉。
   这样写的话 虽然捕获了异常 但并没有把异常报告出来，即使程序有了异常，用户也无法知道
   会导致系统已经出现问题，但因为没有抛出错误，导致用户一直没有发现 可能会影响生产数据
'''

'''
题目7: 设备启停单值状态机
要求:
1. 初始状态为 Idle。
2. 支持三条指令：start / stop / init（输入可用 input，也可在 main 中循环测试）。
3. 合法状态流转仅允许：
   - Idle + start -> Running
   - Running + stop -> Stopped
   - Stopped + init -> Idle
4. 写函数 change_status(current: str, cmd: str) -> str：
   - 合法流转返回新状态字符串；
   - 非法指令（不在 start/stop/init 中）抛 ValueError，提示“非法指令”；
   - 当前状态不允许该指令（如 Running 再 start、Idle 直接 stop/init）抛 ValueError，提示“当前状态 X 不允许执行 Y”。
5. main 中捕获 ValueError，打印具体原因，程序不崩溃；连续操作时状态要更新。
6. 函数不要 sys.exit，用 return / raise。

验收:
- 连续执行 start -> stop -> init 正常流转，最终回到 Idle；
- 重复 start（Running 状态再 start）提示非法；
- 乱序 init（Idle 状态执行 init）提示非法；
- 输入未知指令（如 reboot）提示非法；
- 程序退出码0，不崩溃。

提示:
- 用 if/elif/else 判断当前状态与指令组合，不要用多层嵌套；
- 状态判断要互斥；
- 可先在纸上列状态转移表再写代码；
- 测试至少 5 组：合法流转、重复 start、乱序 init、未知指令、空指令。
'''
#代码区
# def change_status(current: str, cmd: str) -> str:
#     if cmd not in ["start",'stop','init']:
#         raise ValueError("非法指令")
#     elif current not in ["Idle","Running","Stopped"]:
#         raise ValueError("非法指令")
#     elif current == "Idle" and cmd == "start":
#         result = "Running"
#         return result
#     elif current == "Running" and cmd == "stop":
#         result = "Stopped"
#         return result
#     elif current == "Stopped" and cmd == "init":
#         result = "Idle"
#         return result
#     else:
#         raise ValueError(f"当前状态:{current},不允许执行操作:{cmd}")
#
#
# def main():
#     current  = "Idle"
#     try:
#         new_status = change_status(current, cmd="start")
#         current = new_status
#         print(f"当前状态为:{new_status}")
#     except ValueError as e:
#         print(f"操作失败: {e}")
#
#     try:
#         new_status = change_status(current, cmd="stop")
#         current = new_status
#         print(f"当前状态为:{new_status}")
#     except ValueError as e:
#         print(f"操作失败: {e}")
#
#     try:
#         new_status = change_status(current, cmd="init")
#         current = new_status
#         print(f"当前状态为:{new_status}")
#     except ValueError as e:
#         print(f"操作失败: {e}")
#
#     try:
#         new_status = change_status(current, cmd="start")
#         current = new_status
#         print(f"当前状态为:{new_status}")
#     except ValueError as e:
#         print(f"操作失败: {e}")
#
#     try:
#         new_status = change_status(current, cmd="start")
#         current = new_status
#         print(f"当前状态为:{new_status}")
#     except ValueError as e:
#         print(f"操作失败: {e}")
#
#     try:
#         new_status = change_status(current, cmd="init")
#         current = new_status
#         print(f"当前状态为:{new_status}")
#     except ValueError as e:
#         print(f"操作失败: {e}")
#
#     try:
#         new_status = change_status(current, cmd="Rebot")
#         current = new_status
#         print(f"当前状态为:{new_status}")
#     except ValueError as e:
#         print(f"操作失败: {e}")
#
#
# if __name__ == "__main__":
#     main()


'''
题目8: 产量与良率单次计算
要求:
1. 输入三个值：计划数、良品数、不良数。
2. 三个值都转 int，转换失败（ValueError）要提示具体哪个字段不是整数。
3. 校验业务范围：
   - 三个数都不能为负数；
   - 若为负数，提示“XX不能为负数”。
4. 计算总数 = 良品 + 不良。
5. 若总数 > 计划数，打印提示“已超产”（提示后仍继续计算良率，二选一保持一致）。
6. 良率 = 良品 / 总数：
   - 总数为 0 时良率记 0.0%；
   - 否则正常计算；
   - 保留 1 位小数并带 % 输出，如 80.0%、81.8%。
7. 转换失败后不能继续用未转换成功的值做除法/比较。

验收:
- 100 / 80 / 20 -> 总数100、不超产、良率 80.0%；
- 100 / 0 / 0 -> 总数0、良率 0.0%，不除零；
- 100 / 90 / 20 -> 总数110 > 100 提示已超产，良率 81.8%（若继续计算）；
- 输入 abc 或负数 -> 提示明确，程序不崩溃。

提示:
- 防除零判断总数是否为 0，不是判断良品是否为 0；
- 用 f"{rate:.1f}%" 统一格式；
- 超产是业务提示，不是异常类型错误，两者信息分开。
'''
#代码区
# plan_qty = input("请输入计划数量:")
# good_product_qty = input("请输入良品数量:")
# bad_product_qty = input("请输入不良品数量:")
# try:
#     plan_qty = int(plan_qty)
# except ValueError:
#     print("计划数量的值不是整数")
#     sys.exit(1)
#
# try:
#     good_product_qty = int(good_product_qty)
# except ValueError:
#     print("良品数量的值不是整数")
#     sys.exit(1)
#
# try:
#     bad_product_qty = int(bad_product_qty)
# except ValueError:
#     print(f"不良品数量的值不是整数")
#     sys.exit(1)
#
# if plan_qty < 0:
#     print(f"计划数量不能为负数")
#     sys.exit(1)
# elif good_product_qty < 0:
#     print(f'良品数量不能为负数')
#     sys.exit(1)
# elif bad_product_qty < 0:
#     print("不良品数量不能为负数")
#     sys.exit(1)
# else:
#     total_qty = good_product_qty + bad_product_qty
#
# if plan_qty < total_qty:
#     print("已超产")
# if total_qty == 0:
#     print("当前良率为:0.0%")
# else:
#     rate = (good_product_qty / total_qty) * 100
#     print(f"当前良率为:{rate:.1f}%")

'''
题目9: 设备编码清洗与条件校验
要求:
1. 输入设备编码字符串，先 strip() 去除前后空白。
2. 按顺序校验并给出具体错误信息（不要用一句笼统提示覆盖所有错误）：
   - 不能为空：提示“设备编码不能为空”；
   - 必须以 EQ- 开头：提示“设备编码必须以EQ-开头”；
   - 长度至少 6：提示“设备编码长度至少为6”。
3. 每项校验用独立条件/分支，命中即停止或抛异常；全部通过输出：编码合法: XXX（使用清洗后的编码）。
4. 可写校验函数 validate_code(raw: str) -> str，返回清洗后的合法编码或抛 ValueError。

验收:
- "  EQ-001  " -> 清洗后合法，输出“编码合法: EQ-001”；
- "" 或纯空格 -> 提示“设备编码不能为空”；
- "AB-001" -> 提示“必须以EQ-开头”；
- "EQ-1" -> 提示“长度至少为6”；
- 每项错误信息不同且具体。

提示:
- 先 strip 再判空/前缀/长度；
- 可用 startswith("EQ-") 与 len()；
- 注意校验顺序：先判空，再判前缀，再判长度；
- 不要用 try/except 代替业务校验。
'''
#代码区



# def validate_code(raw:str)->str:
#     raw =raw.strip()
#     if raw == "":
#         raise ValueError("设备编码不能为空")
#     elif not raw.startswith("EQ-") :
#         raise ValueError("必须以EQ-开头")
#     elif len(raw) < 6:
#         raise ValueError("长度至少为6")
#     else:
#         return (f"编码合法:{raw}")
#
# def main():
#     test_cases = ["",'ABC-','EQ-','EQ-001','EQ-002']
#     for i in test_cases:
#         try:
#             result = validate_code(i)
#             print(result)
#         except ValueError as e:
#             print(e)
#
#
# if __name__ == "__main__":
#     main()


'''
题目10: 单台设备一次性综合校验
要求:
1. 输入四项：设备编号、状态码、温度、是否点检(y/n)。
2. 所有输入都要做校验：
   - 设备编号：非空字符串；
   - 状态码：转 int，转换失败提示，且只允许 0/1/2；
   - 温度：转 float，转换失败提示；
   - 是否点检：只接受 y/n（可 strip().lower() 兼容大小写，或严格要求小写 y/n）。
3. 失败统一在 main 中捕获并打印具体原因（不要让函数内部直接 sys.exit）。
4. 输出优先级固定为：
   - 最高：非法输入（校验失败直接提示，不再继续判断）；
   - 其次：状态为 2 且温度 > 80 -> 高温报警；
   - 再次：需要点检但未点检（未点检 n）-> 需点检；
   - 最后：关机(0) / 空闲(1) / 运行温度正常(2 且 <=80)。
5. 拆分为至少两个函数：
   - 校验/解析函数（如 validate_and_parse）；
   - 状态判断函数（如 judge_status）；
   都要带 docstring 和类型注解。
6. 不要重复写多份转换逻辑。

验收:
- EQ-01 / 2 / 70 / y -> 运行正常；
- EQ-01 / 2 / 90 / y -> 高温报警；
- EQ-01 / 2 / 70 / n -> 需点检（若高温与未点检同时存在，按优先级先高温报警）；
- 空设备编号 / 非数字状态码 / 非数字温度 / 非 y/n 点检 -> 提示明确，不崩溃。

提示:
- 先全部解析校验成功，再进入业务判断；
- 状态判断用 if/elif/else 互斥；
- 点检输入可统一 strip().lower()；
- main 用 try/except ValueError as e: print(e)。
'''
#代码区


# def validate_and_parse(device_no:str,status_code:str,device_temp:str,is_check:str):
#     '''
#     校验输入的内容并返回处理完成后的数据
#     :param device_no: 设备编号 非空
#     :param status_code: 状态码
#     :param device_temp: 温度
#     :param is_check: 是否点检
#     :return:
#     '''
#     device_no = device_no.strip()
#     status_code = status_code.strip()
#     device_temp = device_temp.strip()
#     is_check = is_check.strip().lower()
#     if device_no == "" or device_no is None:
#         raise ValueError("设备编号不能为空")
#     if status_code == "" or status_code is None:
#         raise ValueError("状态码不能为空")
#     if device_temp == "" or device_temp is None:
#         raise ValueError("温度不能为空")
#     if is_check == "" or is_check is None:
#         raise ValueError("是否点检不能为空")
#     elif is_check not in ('y','n'):
#         raise ValueError("是否点检只能是y或n")
#     try:
#         status_code = int(status_code)
#     except ValueError:
#         raise ValueError("状态码必须是整数")
#     if status_code not in (0,1,2):
#         raise ValueError("状态码只允许0/1/2")
#
#     try:
#         device_temp = float(device_temp)
#     except ValueError:
#         raise ValueError("温度必须是数字")
#
#     result = (device_no,status_code,device_temp,is_check)
#     return result
#
#
# def judge_status(data:tuple):
#     device_no,status_code,device_temp,is_check = data
#     if device_temp > 80:
#         return f"设备:{device_no}高温报警"
#     if is_check != "y":
#         return f"设备:{device_no} 需点检"
#     if status_code == 0:
#         return f"设备:{device_no} 当前状态:关机"
#     elif status_code == 1:
#         return f"设备:{device_no} 当前状态:空闲"
#     else:
#         return f"设备:{device_no} 当前状态:运行，温度正常"
#
# def main() -> None:
#     device_no = input("请输入设备编号:")
#     status_code = input("请输入状态编码:")
#     device_temp = input("请输入当前温度:")
#     is_check = input("请输入是否点检 y=是 n=否:")
#
#     try:
#         data = validate_and_parse(device_no, status_code, device_temp, is_check)
#         result = judge_status(data)
#         print(result)
#     except ValueError as e:
#         print(f"校验失败: {e}")
#         return
#
#
# if __name__ == "__main__":
#     main()



'''
题目11: 找错并修正
要求:
1. 自己写一段包含以下典型错误的代码（可作为注释或临时函数）：
   - if status == 0 or 1:
   - elif not status == 2:
   - raise "包含非法状态码"
   （也可以加入 input 未转 int、异常后未停止等错误）
2. 让 AI 只指出潜在问题，不直接重写；你在注释中记录 AI 建议。
3. 自己修正并运行验证。
4. 注释中必须记录以下四点：
   - 错在哪（逐条列出）；
   - 正确写法是什么；
   - 为什么 status == 0 or 1 恒为真；
   - 为什么非法状态码应该用 else 兜底，而不是 not status == 2。
5. 验证修正版通过输入 0/1/2/9 四组测试，且异常提示明确。

验收:
- 修正版对 0/1/2/9 输出正确；
- 注释包含“AI 建议 -> 我的验证 -> 采纳/拒绝”；
- 不再出现 raise 字符串、or 1 恒真、非法值被说成“非运行”等问题。

提示:
- or 两边必须是完整条件表达式；
- not status == 2 等价 status != 2，会把 9 也说成非运行，语义不准；
- Python 3 不能 raise 字符串，必须 raise ValueError("...")；
- 不盲信 AI，自己跑对比验证。
'''
#代码区

#原始异常代码
# device_no = input("请输入设备编号:")
# status_no = input("请输入状态码:0=关机 1=空闲 2=运行:")
# device_temp = input("请输入设备当前温度:")
#
# try:
#     status_no = int(status_no)
# except ValueError as e:
#     print("状态码必须是数字")
#
# try:
#     device_temp = float(device_temp)
# except ValueError as e:
#     print("温度必须是数字")
#
# if status_no == 0 or status_no == 1:
#     print(f"设备:{device_no} 当前状态:关机或空闲")
# elif not status_no == 2:
#     print(f"设备{device_no}当前未运行，处于非运行状态")
# elif status_no == 2:
#     if device_temp > 80:
#         print(f"设备{device_no}当前状态温度超过阈值")
#     else:
#         print(f"设备{device_no}当前状态:正常运行，温度正常")

# ================= 题目11：找错并修正记录 =================
# 原始错误代码见上方注释/函数（status_no == 0 or 1、not status_no == 2、raise 字符串等）。
#
# 错在哪（逐条）：
# 1. `if status_no == 0 or 1`：`or` 右边是字面量 1，不是条件表达式，整个表达式恒为 True。
# 2. `elif not status_no == 2`：等价 `status_no != 2`，会把非法状态 9 说成“非运行”，语义错误。
# 3. 0 和 1 合并输出“关机或空闲”，没有区分关机/空闲。
# 4. `try/except` 只 print 未停止，转换失败后继续用字符串比较，可能 TypeError。
# 5. `raise "包含非法状态码"`：Python 3 不能 raise 字符串，必须 raise ValueError(...)。
# 6. 高温文案不清晰，非法状态未落到“未知”。
#
# AI 建议 -> 我的验证 -> 采纳/拒绝：
# - AI建议1：or 两边必须是完整条件，改成 status_no == 0 or status_no == 1。
#   我的验证：`status == 0 or 1` 对任意 status 都返回 True，输入 9 也成立；改写后 9 不再命中。
#   采纳：是。
# - AI建议2：非法状态用 else 兜底“未知”，不用 not status == 2。
#   我的验证：输入 9 时旧代码输出“非运行”，新代码输出“未知”，更准确。
#   采纳：是。
# - AI建议3：转换失败后 sys.exit(1) 停止，避免继续比较字符串。
#   我的验证：输入 2/ABC 旧代码会 TypeError 崩溃；加 sys.exit 后提示“温度必须是数字”并退出码1。
#   采纳：是。
# - AI建议4：raise 字符串改 raise ValueError("包含非法状态码")。
#   我的验证：Python3 运行 `raise "xx"` 报 TypeError；改 ValueError 后正常抛出。
#   采纳：是。
#
# 为什么 `status == 0 or 1` 恒为真：
#   优先级解析为 `(status == 0) or 1`；`1` 在布尔上下文为 True，所以整个表达式恒为 True。
#
# 为什么非法状态用 else 兜底而不是 `not status == 2`：
#   `not status == 2` 等价 `status != 2`，所有非 2 的值（包括 9、-1、99）都会进入该分支并说成“非运行”，
#   语义不准确且吞掉非法值；用 if/elif/else 显式列 0/1/2，再用 else 兜底“未知”，非法值不会被误分类。


# def check_status(status_no: str) -> None:
#     try:
#         status = int(status_no)
#     except ValueError:
#         raise ValueError("状态码必须是整数") from None
#
#     if status == 0:
#         print("设备当前状态:关机")
#     elif status == 1:
#         print("设备当前状态:空闲")
#     elif status == 2:
#         print("设备当前状态:运行")
#     else:
#         print("设备当前状态:未知")
#
# if __name__ == "__main__":
#     value = input("请输入状态码:")
#     try:
#         check_status(value)
#     except ValueError as e:
#         print(e)
#         sys.exit(1)

'''
题目12: 退出码与异常兜底边界
要求:
1. 写 main()：
   - 输入一个状态码并尝试转 int；
   - 校验成功（如只允许 0/1/2）正常结束，退出码 0；
   - 失败时打印具体错误信息后调用 sys.exit(1)。
2. 在注释中说明：
   - sys.exit() 与 sys.exit(1) 的区别（默认退出码、语义差异）；
   - 为什么不要用 except Exception: pass 吞掉所有异常；
   - 为什么 SystemExit 不会被 except Exception 捕获（BaseException 继承关系）；
   - 独立脚本顶层与函数内部使用 sys.exit 的区别（函数内优先 return/raise）。
3. 分别测试正常输入和异常输入（空、abc、3），观察 PyCharm 退出代码。
4. 可补充：在 CMD 中用 echo %ERRORLEVEL% 查看退出码。

验收:
- 异常输入时 PyCharm 显示退出代码 1；
- 正常输入退出代码 0；
- 注释包含上述三点解释；
- 能口述退出码是给操作系统/调度器/CI 看的，0 成功、非 0 失败。

提示:
- sys.exit() 默认退出码 0，等价 sys.exit(0)；
- sys.exit(1) 表示异常退出；
- SystemExit 继承 BaseException，不属于 Exception；
- 不要在可复用函数里随意 sys.exit，函数应 raise，顶层 main 捕获后再退出。
'''
#代码区

import sys

def main() -> None:
    status_code = input("请输入状态码(0=关机,1=空闲,2=运行):")

    if status_code is None or status_code.strip() == "":
        print("状态码不能为空")
        sys.exit(1)

    try:
        status_int = int(status_code)
    except ValueError:
        print("状态码必须是整数")
        sys.exit(1)

    if status_int not in (0, 1, 2):
        print("状态码只允许0/1/2")
        sys.exit(1)

    print(f"状态码合法: {status_int}")

if __name__ == "__main__":
    main()

# 1. sys.exit() 与 sys.exit(1)：
#    - sys.exit() 等价 sys.exit(0)，默认退出码0，表示正常结束；
#    - sys.exit(1) 退出码1，表示异常/失败结束；
#    - 退出码给操作系统、父进程、调度器、CI 判断成功/失败，不是给普通函数传值。
#
# 2. 为什么不要 except Exception: pass：
#    - 静默吞掉所有异常，程序表面正常但错误被隐藏；
#    - MES/生产场景会导致脏数据继续流转，问题难以追溯；
#    - 应精确捕获并打印/记录/退出。
#
# 3. 为什么 SystemExit 不会被 except Exception 捕获：
#    - SystemExit 继承 BaseException，不属于 Exception；
#    - except Exception 只捕获 Exception 子类，所以不会把 sys.exit() 当作普通异常拦住；
#    - 若确实要捕获退出，需要 except SystemExit（一般不这么写）。
#
# 4. 函数内与脚本顶层使用 sys.exit：
#    - 可复用函数内优先 return / raise，让调用方处理；
#    - 脚本顶层入口 main 捕获后，再 sys.exit(1) 告知外部失败。
