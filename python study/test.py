# num1 = 3
# num2 = 4
# num3 = num1/num2   #除法
# num3 = num1//num2   #除法,取整数
# num3 = num1%num2   #除法,取余数
# num3 = num1*num2     #乘法
# num3 = num1**num2     #幂次方
# num3 = num1+num2     #加法
# num3 = num1-num2     #减法
# print(num3)


# num1 = 4
# num1 += 3  #等同于num1 = num1 + 3
# num1 -= 3  #等同于num1 = num1 - 3
# num1 /= 3  #等同于num1 = num1 / 3
# num1 //= 3  #等同于num1 = num1 // 3
# num1 %= 3  #等同于num1 = num1 % 3
# num1 *= 3  #等同于num1 = num1 * 3
# num1 **= 3  #等同于num1 = num1 ** 3

#将53333秒，转化成时分秒
# 使用下面代码实现
# num3 = num1//num2   #除法,取整数
# num3 = num1%num2   #除法,取余数
# all_seconds = 53338
# hour = all_seconds // 3600
# remain_seconds = all_seconds % 3600
# minutes = remain_seconds // 60
# seconds = remain_seconds % 60
# print(f'{hour}时{minutes}分{seconds}秒')

# 容器：存储数据的, 列表,字典,元组,集合
# 列表 []， ["jame", "sherry", "tony", "jake"], 特点：支持增删改查， 可变类型
# 字典 {}   {key：value}， {"name":"jame", "age":24, "hobby":"basketball"} key的特点：key是唯一的，不可变类型， 字典的特点：支持增删改查
# 元祖 ()， ("jame", "sherry", "tony", "jake")  特点：仅仅支持查询，不可变类型，查询速度特别高
# 集合 {}  {"jame", "sherry", "tony", "jake"}   特点：无序的，去重的，支持增删改查
#################################

# 列表 []， ["jame", "sherry", "tony", "jake"], 特点：支持增删改查， 可变类型
######################################################################

#声明列表

# list1 = []   #声明空的列表
# list1 = list()   #使用pyhton提供的list方法声明列表
# print(type(list1))

# list1 = ["jame", "sherry", "tony", "jake", "sherry"]   #index: 0,1,2,3
# list2 = [23,43,34,433,33,3,22,232]

# 添加数据:
# list1.append("小红")   #在列表最后的地方添加元素
# list1.insert(3, "小红")
# print(list1)

# 更新数据:
# list1[1] = "apple"
# print(list1)

# 通过索引删除元素
# del list1[1]    #del全程：delete
# print(list1)

#使用remove方法删除元素
# list1.remove("sherry")
# print(list1)

# 获取区间数据:
# list2 = list1[1:3]   #左闭右开
# print(list2)

# 通过索引获取值:
# value = list1[2]
# print(value)

# 计算列表元素的总和
# total = sum(list2)    #python提供的sum方法
# print(total)

# 获取元素的个数:
# length = len(list1)
# print(length)

# 列表之间的合并:
# list1.extend(list2)
# print(list1)

# 获取最大值，获取最小值:
# max_value = max(list2)
# min_value = min(list2)
# print(max_value)
# print(min_value)

# 统计元素出现的次数:
# amount = list1.count("sherry")
# print(amount)

# 获取某个元素的索引:
# index = list1.index("sherry")
# print(index)

# 1.默认删除列表最后一个元素, 2.如果放值的话，放索引,删除指定索引对应的数据
# value = list1.pop()
# print(value)
# print(list1)

# value = list1.pop(1)
# print(list1)
# print(value)

# 列表倒序
# list1.reverse()
# print(list1)

# 列表排序, 1.默认是按照从小到大排序， 2.当在小括号里面放上reverse=True，将会从大到小排序
# list2.sort()
# print(list2)

# list2.sort(reverse=True)
# print(list2)

#for in循环
##########################################################################
# for name in ["jame", "sherry", "tony", "jake"]:
#     print(name)

#range()生成整数序列
#######################################################################
# range(3) # [0,1,2]

# for _ in range(3):
#     print("hello world")

# if elif else判断语句
###############################################################
# name = "tony111"
# print(name == "jame")   #结果是bool类型

# if name == "jame":
#     print("jame")
# elif name == "jake":
#     print("jake")
# elif name == "tony":
#     print("tony")
# elif name == "sherry":
#     print("sherry")
# elif name == "jony":
#     print("jony")
# else:
#     print("other people")










