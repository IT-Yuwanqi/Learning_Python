# -*- coding: utf-8 -*-
"""
@file        : Python_Learning_Stage_one_Week_01.py
@date        : 2026/12/14 18:00
@author      : wanqi.yu1
@email       : 2395512467@qq.com
@description : Week01 Python基础：变量/类型/条件/GitHub上传/AI提问
"""

'''
day 1
目标: 变量、数据类型、type()、类型转换、try/except 捕获转换失败
'''
# 在这里写你的 day1 代码

name = "Yuwanqi"
age = 26
height = 1.74
is_engineer = True

print(f"name的值:{name}+{type(name)}")
print(f"age的值:{age}+{type(age)}")
print(f"height的值:{height}+{type(height)}")
print(f"is_engineer的值:{is_engineer}+{type(is_engineer)}")

print(int("100")+1)
print(str(100)+"1")
print(float("1.5"))

try:
    print(int("ABC"))
except ValueError as e:
    print(f"error message:{e},输入的值无法转换，请输入正确的值")

'''
day 2
目标: input/print、f-string、算术与比较运算符
'''
# 在这里写你的 day2 代码
device_no = input("请输入设备编号:")
status_no = input("请输入状态码:0=关机 1=空闲 2=运行")
try:
    status_no = int(status_no)
except ValueError as e:
    print("状态码必须是数字")
else:
    if status_no == 0:
        print(f"设备:{device_no} 当前状态:关机")
    elif status_no == 1:
        print(f"设备:{device_no} 当前状态:空闲")
    elif status_no == 2:
        print(f"设备:{device_no} 当前状态:运行")
    else:
        print(f"设备:{device_no} 当前状态:其他")
'''
day 3
目标: if/elif/else、and/or/not、缩进
'''
# 在这里写你的 day3 代码
device_no = input("请输入设备编号:")
status_no = input("请输入状态码:0=关机 1=空闲 2=运行")
try:
    status_no = int(status_no)
except ValueError as e:
    print("状态码必须是数字")
else:
    if status_no == 0:
        print(f"设备:{device_no} 当前状态:关机")
    elif status_no == 1:
        print(f"设备:{device_no} 当前状态:空闲")
    elif status_no == 2:
        print(f"设备:{device_no} 当前状态:运行")
    else:
        print(f"设备:{device_no} 当前状态:其他")

'''
day 4
目标: GitHub 网页建仓、上传 week01、写 README、理解 commit
'''
# day4 主要是网页操作，可在本段写操作记录与截图路径
#仓库url:https://github.com/IT-Yuwanqi/Learning_Python
#上传方式:手动创建仓库后 点击AddFile按钮上传
#Commit messgae:上传了day1-day4的代码 并提交了Readme文件


'''
day 5
目标: AI 四段式提问、让 AI 解释代码、记录 ai-notes
'''
# 在这里写你的提问模板与验证记录


'''
Week_End
目标: 综合——设备状态判断器（输入状态码→中文列表+计数+占比+异常处理）
'''
# 在这里写综合工具代码
