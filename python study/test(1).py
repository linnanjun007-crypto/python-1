#异常处理
########################################

# try:                        #正常逻辑走这里
#     pass
# except Exception:           #一旦发生异常就会走这里
#     pass
# finally:                    #"这里肯定1会走，也就是说收尾功能"
#     pass


# try:
#     data = ["jame", "sherry", "tony", "jake"]
#     name = data[2]
#     value = 1/0
#     print("程序")
# except ZeroDivisionError:   #只要是ZeroDivisionError错误，就会走这里
#     print("0不能作为除数")
# except IndexError:           #只要是IndexErrorc错误，就会走这里
#     print("发生索引错误")
# except Exception as e:       #上面的异常都不满足的情况下，会走这里
#     print("发生了异常")
#     raise e                  #将异常抛出来
# finally:
#     print("程序结束")

#函数（方法）：封装逻辑的
################################################################
# def add_data():                              #定义函数
#     data = ["jame", "sherry", "tony"]
#     data.append("小红")
#     print(data)
#
# def delete_data():                           #定义函数
#     data = ["jame", "sherry", "tony"]
#     del data[0]
#     print(data)
#
#
# add_data()                                 #调用函数
# delete_data()                              #调用函数

#回归容器，或者字符串的方法
#################################################
# data = ["jame"]
# data.append("小红")


#参数：用于函数内部使用
###############################################
# def add_data(name):                     #形参
#     data = ["jame", "sherry", "tony"]
#     data.append(name)
#     print(data)
#
#
# add_data("小红")               #传实参


#函数的默认参
###############################################
# def add_data(name="小红"):                     #默认参
#     data = ["jame", "sherry", "tony"]
#     data.append(name)
#     print(data)
#
#
# add_data("小强")

#传多个参数
##############################################
# def add_data(*args, **kwargs):                     #可以传多个参数
#     print("args", args)                           #args:元组
#     print("kwargs", kwargs)                       #kwargs： 字典
#
#
# add_data("小强", "小李", "jake", "tony", name="jame", age="age")


#关键字参数传参
##############################################
# def add_data(name="小红", age=23):
#     data = ["jame"]
#     data.append(name)
#     data.append(age)
#     print(data)
#
# add_data(age=10)

#返回值：将函数内部处理的结果，让外部去使用
####################################################
# def add_data():
#     data = ["jame", "jony"]
#     data.append("小强")
#     return data
#
# results = add_data()
# print(results)


#########例子一
# def add_data():
#     data = ["jame", "jake", "tony"]
#     data.append("小强")
#     print(f'add_data函数的data的结果是{data}')
#     return data
#
#
# def delete_data(results):
#     del results[0]
#     print(f'adelete_data函数的data的结果是{results}')
#
#
# def main():
#     data = add_data()
#     delete_data(data)
#
# main()

#####################例子2
# def filter_data():
#     results = []
#     total = 0
#     data = ["jame_1", "tony_1", "jony_1", "sherry_2"]
#     for name in data:
#         total += 1
#         if name.startswith("j"):
#             num = name.split("_")[1]
#             if num == "1":
#                 results.append(name)
#     return results, total
#
#
# def print_info(data, num):
#     if num >3:
#         print(num)
#     for name in data:
#         print(name)
#
#
# def main():
#     data, num = filter_data()
#     print_info(data, num)
#
# main()

# 库的使用
###################################################################
import os                    #1.获取系统数据，2.拼接路径, 3..............
import random                #随机库
import time                  #时间操作的库
from datetime import datetime, timedelta        #日期操作的库. datetime：日期， timedelta：时间数据
from pathlib import Path     #路径操作的库

#time
###################################################################
# timestamps = int(time.time())     #获取当前的时间戳
# print(timestamps)

# time.sleep(5)                       #延迟执行
# print("test")

#random
###################################################################
# random_value = random.randint(1,10)   #从1到10里面随机去一个值
# print(random_value)

# random_value = random.choice(["jame", "sherry", "jake", "jony"])  #从列表里面随机取一个数字
# print(random_value)

# os
###################################################################
# cpu_amount = os.cpu_count()
# print(cpu_amount)

# datetime
##################################################################

# now = datetime.now()      #获取当前的日期，精确到时分秒
# datetime1 = now.date()    #获取当前的日期
# datetime1 = now.strftime("%Y-%m-%d %H:%M:%S")  #格式化时间
# future_time = now + timedelta(days=2)
# print(future_time)


#第三方库， 使用pip安装 pip install pandas
#########################################################################

#读数据内容
# import pandas as pd
# df = pd.read_excel("tmp.xlsx")
# print(df)

#写入数据到excel文件
# import pandas as pd
#
# data ={
#     "name": [f'jame_{i}' for i in range(100000)],
#     "age": [random.randint(0,120) for i in range(100000)]
# }
# df = pd.DataFrame(data)
# df.to_csv("data.csv", index=False)


#自定义模块
############################################################################
# from test1 import play
# play()


#文件操作
###########################################################################

#将数据写入到文件
#第一个参数是文件的路径，第二个参数r:read, w:write, a:追加写入， 第三个参数encoding:编码， utf-8:支持中文

# 1.找data.txt文件路径
# current_file_path = Path(__file__).resolve()   #当前执行文件的绝对路径
# basic_dir = current_file_path.parent     #父级路径
# data_file_path = os.path.join(basic_dir, "tmp", "data.txt")

#读文件内容
# with open(data_file_path, "r", encoding="utf-8") as f:
#     data = f.read()
#     print(data)

#将数据覆盖写入到文件
# with open(data_file_path, "w", encoding="utf-8") as f:
#     f.write("jame is good")
#     print(f"数据写入成功")

#将数据追加写入到文件
# with open(data_file_path, "a", encoding="utf-8") as f:
#     f.write("jame is good\n")   #\n：换行
#     print(f"数据写入成功")


#装饰器:不影响主函数的功能，为其增加新的功能
###################################################################
#最简单装饰器
# def wrapper(func):
#     def h(*args, **kwargs):
#         funcs = func(*args, **kwargs)
#         return funcs
#     return h


#需求：使用装饰器测试函数花费的时间
# def consume_time(func):    #func:被装饰函数的名字
#     def inner(*args, **kwargs):  #*args, **kwargs: 被装饰函数的参数
#         print("进入到装饰器")
#         start_time = int(time.time())
#         funcs = func(*args, **kwargs)  #调用被装饰函数， main(*args, **kwargs)
#         end_time = int(time.time())
#         print(f"函数花费的时间是{end_time-start_time}秒")
#         return funcs
#     return inner
#
#
# @consume_time                  #main函数使用了consume_time装饰器
# def main():
#     time.sleep(3)
#     print("main")
#
# @consume_time                  #main1函数使用了consume_time装饰器
# def main1():
#     time.sleep(5)
#     print("main1")
#
# main()
# main1()

#递归：1.函数内部调用自己的函数，2.函数必须加参数， 3.有个条件让程序终止
#####################################################
#
# data = [f"jame_{i}" for i in range(500)]
#
#
# def delete_data(data):
#     if data:
#         name = data.pop()
#         print(f'已经删除了{name}')
#         delete_data(data)
#     else:
#         print("程序结束")
#
#
# delete_data(data)







