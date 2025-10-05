# from pathlib import Path   #路径操作的库
# import os
# import pandas as pd  #数据分析的库
#
# current_file_path = Path(__file__).resolve()  #当前文件绝对路径
# basic_dir = current_file_path.parent    #parent：父级路径
# data_file_path = os.path.join(basic_dir, "tmp", "data.xlsx")      #os.path.join:拼接路径
# df = pd.read_excel(data_file_path)
# print(df)


#递归
##############################################################################
# 需求1  给一个数字，求这个数字下面所有正整数的和

# def sum_value(num):
#     if num ==1:
#         return num
#     else:
#         return num + sum_value(num-1)
#
#
# total = sum_value(7)
# print(total)

#需求2： 将data目录下所有的只要是data.json文件，将这个文件的路径存入到字典里面，作为key，value就是文件内容，使用递归实现
# from pathlib import Path
# import os
# import json
#
# basic_dir = Path(__file__).resolve().parent
# data_path = os.path.join(basic_dir, "python基础", "data")
#
# results = {}
# def find_data_json_file_and_read_file_content(data_path, results):
#     names = os.listdir(data_path)    #列出当前目录下所有的文件名或者文件夹名
#     for name in names:
#         path = os.path.join(data_path, name)
#         if os.path.isfile(path):     #os.path.isdir判断这个路径是不是文件
#             if path.endswith("data.json"):
#                 with open(path, "r", encoding="utf-8") as file:
#                     data = json.load(file)
#                     results[path] = data
#
#         else:
#             find_data_json_file_and_read_file_content(path, results)
#
#
# find_data_json_file_and_read_file_content(data_path, results)
# print(results)

#面相对象(类)：封装方法的， 类里面的方法分为三种。 1.实例方法【默认】，2静态方法， 3.类方法
###############################################################

# class Students:     #self：类的实例
#
#     sex = "boy"
#
#     def __init__(self, name, age):    #魔法方法也是实例方法， 实例化属性
#         self.name = name
#         self.age = age
#
#     def add_student(self):   #自定义的实例方法
#         print("add_student")
#         print(self.name)
#         print(self.sex)
#
#     def delete_data(self):
#         print("delete_data")
#
#     def handle(self):            #类里面的成员想要相互调用的话，需要加上self
#         self.delete_data()
#
#
# student = Students("jame", 24)    #类的实例化
# student.add_student()   #调用类里面的方法


# class Test:
#
#     sex = "boy"                              #类的属性
#
#     @classmethod                             #使用classmethod装饰器以后，add_data函数变成类方法
#     def add_data(cls):
#         print("add_data")
#         print(cls.sex)
#
#     @classmethod
#     def delete_data(cls):
#         print("delete_data")
#
#     @classmethod
#     def handle(cls):                           #调用其他的类方法
#         cls.delete_data()
#
#
# Test.handle()      #不需要实例化，直接使用类名调用方法就可以了


# class Utils:
#
#     @staticmethod                             #使用staticmethod装饰器定义静态方法
#     def write_file():
#         print("write_file")
#
#     @staticmethod                             # 使用staticmethod装饰器定义静态方法
#     def read_file():
#         print("read_file")
#
#
# Utils.read_file()     #不需要实例化，直接使用类名调用方法就行


# class Handle:
#
#     def jump(self):    #self:类的实例化
#         print("jump")
#
#     @classmethod
#     def play(cls):     #cls:类名
#         cls().jump()
#         print("play")
#
#
# Handle.play()

#类的继承
################################

# class A:
#     def test(self):
#         print("test")
#
#
# class B(A):
#     def play(self):
#         print("play")
#
#
# b = B()
# # b.play()
# b.test()


#学生管理系统
##################################################################
#需求：实现一个学生管理系统，1.有添加学生，2.删除学生，3.更新学生信息，4.查询所有学生信息，5.将学生信息写入到文件，6.从文件里面将学生信息导入到学生管理系统

class Student:    #封装了学生所有的属性
    def __init__(self, student_id, name, age, gender, major):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gender = gender
        self.major = major

    def __str__(self):   #实例化类的时候，会描述类信息
        return f"学号: {self.student_id}, 姓名: {self.name}, 年龄: {self.age}, 性别: {self.gender}, 专业: {self.major}"


class StudentManagementSystem:
    def __init__(self):
        self.students = {} #key：student_id，value:类的实例Student(student_id, name, age, gender, major)

    def add_student_info(self, student_id, name, age, gender, major):
        if student_id in self.students:
            print(f'{student_id}的学生已经存在于学生管理系统')
        else:
            self.students[student_id] = Student(student_id, name, age, gender, major)
            print(self.students)
            print(f'学号为{student_id}的学生已经添加进学生管理系统')

    def delete_student_info(self):
        pass

    def update_student_info(self):
        pass

    def get_all_student_info(self):
        pass

    def write_students_info_to_file(self):
        pass

    def read_all_student_info_from_file(self):
        pass


management_system = StudentManagementSystem()
management_system.add_student_info(1,"jame", 23, "boy", "软件")



