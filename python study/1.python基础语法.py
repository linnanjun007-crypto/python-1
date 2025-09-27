#数据类型
########################################
# 字符串类型
# data = "hello;world;jame"
# str1 = "hello wrold"
# str2 = str1[2]            #通过索引获取值
# str1[0:4]
# str1[1:]
# str1[-3:]
# str1[0:4:1]
# str1[::]
# str1[::-1]

#【实践】
# 对于字符串 s = "Python-3.9.1"，如何只获取版本号部分（"3.9.1"）
# 获取字符串"Python"中所有奇数索引的字符


# 首字母大写
# str1 = str.capitalize()

# 转换为小写
# str1 = str.lower()
#
# 转换为大写
# str1 = str.upper()

# 去除两边空格
# str1 = str.strip()

#分割字符串
# lst1= str.split()

#统计元素出现的次数
# amount = str.count()

# #统计元素第一次出现的索引
# index = str1.index("o")
# print(index)

#字符串替换
# data1 = data.replace(";", ",")   #第一个参数是被替换的值，第二个参数是要替换的值
# print(data1)

#字符串中的每个单词，首字母大写
# str2 = str1.title()
# print(str2)

# #以哪些字符开头，结果是bool类类型
# res = str1.startswith("hel")
# print(res)

# #以哪些字符结尾，结果是bool类类型
# res = str1.endswith("lo")
# print(res)

#字符串中传变量
# str2 = "jame {}".format(str1)
# print(str2)

# str2 =f'jame {str1}'
# print(str2)

#【实践】
# 将字符串 "I like Java" 中的 "Java" 替换为 "Python"
# 将字符串 "apple,banana,orange" 用逗号分割成列表


########################################
# 整数类型
# int1 = 4
# int("4")

# 浮点数类型
# float1 = 4.0
# float(4)

# num3 = num1 / num2      #这个是除以
# num3 = num1 // num2    #这个是整除
# num3 = num1 % num2     #取余数的
# num3 = num1 * num2     #乘积
# num3 = num1 + num2     #加号
# num3 = num1 - num2     #减号
# num3 = num ** num2     #幂运算

# num = 4
# num += 3       #等同于 num = num+3
# num -= 3       #等同于 num = num-3
# num *= 3       #等同于 num = num*3
# num /= 3       #等同于 num = num/3
# num //= 3       #等同于 num = num//3
# num **= 3       #等同于 num = num**3
# print(num)


# initial_seconds = 15002
# hour = initial_seconds // 3600
# remaining_seconds = initial_seconds % 3600
# minutes = remaining_seconds // 60
# seconds = remaining_seconds % 60
# print(f'{hour}时{minutes}分{seconds}秒')

#【实践】
# 求63除以4的余数
# 求3的4次方的值

#列表
########################################
# 定义数据
list1 = ["a", "b", "c"]
list2 = ["1", "2", "3"]

# 添加数据:
# list1.append(元素)   #在列表最后的地方添加元素
# list1.insert(index, 元素)

# 更新数据:
# list1[index] = "apple"

# 通过索引删除元素
# del list1[index]

#使用remove方法删除元素
# list1.remove("sherry")

# 1.默认删除列表最后一个元素, 2.如果放值的话，放索引,删除指定索引对应的数据
# value = list1.pop()
# print(value)
# print(list1)

# value = list1.pop(1)
# print(list1)
# print(value)

# 获取区间数据:
# list1[1:3]

# 通过索引获取值:
# list1[index]

# 计算列表元素的总和
# sum(list2)

# 获取元素的个数:
# len(list1)

# 列表之间的合并:
# list1.extend(list2)

# 获取最大值，获取最小值:
# max(list2)
# min(list2)

# 统计元素出现的次数:
# list2.count("fruits")

# 获取某个元素的索引:
# list2.index("apple")

# 列表倒序
# list1.reverse()

# 列表排序, 1.默认是按照从小到大排序， 2.当在小括号里面放上reverse=True，将会从大到小排序
# list2.sort()
# print(list2)

# list2.sort(reverse=True)
# print(list2)

#【实践】
# 使用insert()方法在列表的第二个位置插入一个apple
# [34,23,14,14,4,2,4,2,3],对这个列表排序


#for循环列表,是将里面的元素一个个拿出来

#if elif else判断语句

# list1 = ["jame_1", "sherry_2", "tony_1", "jake_2", "jony_1"]
# results = []
# total = 0
# for name in list1:
#     total += 1
#     if name.startswith("j"):
#         num = name.split("_")[1]
#         if num == "1":
#             results.append(name)

#【实践】
# 编写一个程序，找出列表[10, 45, 37, 40, 30]中第二大的数
# 编写一个程序，将一个二维列表[[1, 2], [3, 4], [5, 6]]扁平化为[1, 2, 3, 4, 5, 6]

#字典，特点是key: value, key永远是唯一的
########################################

#声明字典类型：
# dict1 = {}
# dict1 = dict()

# 定义数据
# dict1 = {"name": "jame", "age": "24"}
# dict2 = {"sex": "boy"}

#添加key和value
# dict1["fruits"] = "apple"
# print(dict1)

#更新字典某个key的值
# dict1["name"] = "jony"

#删除key, value
# del dict1["name"]

#删除key, value
# value = dict1.pop("name")
# print(dict1)
# print(value)

#删除字典最后一对数据
# key_value = dict1.popitem()
# print(dict1)
# print(key_value)

#查看字典key的数量
#length = len(dict1)

#清空字典数据
# dict1.clear()

#通过key获取value的值
# value = dict1["name"]
# value = dict1.get("name", "小红")

#获取字典的所有的key和value的值，然后转化成列表
# data = dict1.items()
# result = list(data)

#获取字典所有的keys，然后转化成列表
# keys = dict1.keys()
# print(list(keys))

#获取字典所有的values，然后转化成列表
# values = dict1.values()
# print(list(values))

#将dict2的数据合并到dict1里面
# dict1.update(dict2)

#【实践】
# {"jame":106, "sherry":89, "tony":121, "jony": 132},
# 获取字典中所有值的总和
# 将字典的键和值互换

#元祖, 不可变类型（不能增加数据，不能删除数据，只能查看数据）
##################################################

#元祖的定义
# tuple1 =()
# tuple1 = tuple()
# tuple1 = (1,)

#定义数据
tuple1 = (1,2,3,4,5)
tuple2 = (6,7)

#查看元祖里面元素的个数
# length = len(tuple1)

#统计元素出现的次数
# amount = tuple1.count(2)
# print(amount)

# 元组解包
# x, y = tuple2
# print(x)
# print(y)

# 元组重复
# result = tuple2 * 3
# print(result)

#查找元素第一次出现的位置
# index = tuple1.index(2)
# print(index)

#获取元祖指定区间的数据
# data = tuple1[0:3]

#元祖之间数据的合并
# tuple3 = tuple1 + tuple2

#获取元祖的最大值和最小值
# max_value = max(tuple1)
# min_value = min(tuple1)

#【实践】
# 给定元组(1, 2, 3, 4, 5)，使用for循环创建一个新元组，包含原元组中每个元素的平方。
# 使用for循环和if语句统计元组(1, 2, 3, 4, 5, 6)中奇数和偶数的个数。

#集合, 无序，不可重复的，内部元素只能包含不可变
##################################################

#集合的定义
# set1 = set()

#定义数据
set1 = {'apple', 'banana', 'orange'}
set2 = {'apple', "red"}

#添加单个元素, 添加多个元素
# set1.add('1')
# set1.update(['kiwi', 'mango'])

#查看集合元素的个数
# len(set1)

# 移除元素，remove如果元素不存在会报错, discard如果元素不存在不会报错
# set1.remove('banana')
# set1.discard('kiwi222')

# 随机移除并返回集合中的一个元素
# random_value = set1.pop()
# print(random_value)
# print(set1)

#清空集合的数据
# set1.clear()
# print(set1)

#并集
# set3 = set1.union(set2)

#交集
# set3 = set1.intersection(set2)

#差集
# set3 = set1.symmetric_difference(set2)

#子集
# result = set1.issubset(set2)

#父集
# result = set1.issuperset(set2)

#【实践】
# list1 = [1, 2, 2, 3, 4, 4, 5]
# 使用集合去除列表中的重复元素。


# 循环语句
##################################################
# for循环, while循环
# break - 立即退出循环
# continue - 跳过当前迭代，进入下一次循环
# pass 空操作，占位符

# while 判断条件


#逻辑判断
##################################################
# 条件语句
# name = "jame"
# if name=="jame":
#     print("jame")
# elif name=="xiaohong":
#     print("xiaohong")
# else:
#     print("other")


##################################################
# 用于生成一个整数序列
# range(1,100)

#列表推导式
##################################################
# data = [i for i in range(100)]


# 比较运算符
##################################################
# 比较运算符,得到的结果都是bool
# ==, !=, >, <, >=, <=  #boolen

#逻辑运算符
# and, or

# 成员运算符
# in, not in

#【实践】
# 需求：声明一个100个元素的列表，如["jame_1", "jame_2", "jame_3", ............],使用while循环删除里里面的每个元素，如果元素后面的数字大于60，将对应的元素，放到新的列表里面

##################################################
# #抓异常，提示友好信息
# try:
#     data = ["1","2"]
#     val = data[8]
#     # 1/0
#     # set1.remove('bananadffds')
# except KeyError:
#     print("KeyError")
# except ZeroDivisionError:
#     print("ZeroDivisionError")
# except Exception as e:
#     raise e
# finally:
#     print("finish")












