# 学生管理系统
# 1.定义学生类
# 2.定义学生管理系统类，包含添加学生，删除学生，更新学生信息，获取学生信息，列出所有的学生，从文件中读取学生信息，将学生信息保存到文件

class Student:
    """学生类，用于表示单个学生的信息"""

    def __init__(self, student_id, name, age, gender, major):
        self.student_id = student_id  # 学号
        self.name = name  # 姓名
        self.age = age  # 年龄
        self.gender = gender  # 性别
        self.major = major  # 专业

    def __str__(self):
        """返回学生信息的字符串表示"""
        return f"学号: {self.student_id}, 姓名: {self.name}, 年龄: {self.age}, 性别: {self.gender}, 专业: {self.major}"


class StudentManagementSystem:
    """学生管理系统类"""

    def __init__(self):
        self.students = {}  # 用字典存储学生信息，键为学号，值为Student对象

    def add_student(self, student_id, name, age, gender, major):
        """添加学生"""
        if student_id in self.students:
            print(f"学号为 {student_id} 的学生已存在！")
        else:
            self.students[student_id] = Student(student_id, name, age, gender, major)
            print(f"成功添加学生: {name}")

    def delete_student(self, student_id):
        """删除学生"""
        if student_id in self.students:
            student = self.students.pop(student_id)
            print(f"已删除学生: {student.name}")
        else:
            print(f"学号为 {student_id} 的学生不存在！")

    def update_student(self, student_id, name=None, age=None, gender=None, major=None):
        """更新学生信息"""
        if student_id in self.students:
            student = self.students[student_id]
            if name: student.name = name
            if age: student.age = age
            if gender: student.gender = gender
            if major: student.major = major
            print(f"已更新学号为 {student_id} 的学生信息")
        else:
            print(f"学号为 {student_id} 的学生不存在！")

    def list_all_students(self):
        """显示所有学生信息"""
        if not self.students:
            print("当前系统中没有学生记录。")
            return

        print("===== 所有学生信息 =====")
        for student_id, student in self.students.items():
            print(student)
        print("=======================\n")


    def get_student(self, student_id):
        """查询学生信息"""
        student = self.students.get(student_id)
        if student:
            return student
        else:
            print(f"学号为 {student_id} 的学生不存在！")
            return None


    def save_to_file(self, filename="students.txt"):
        """将学生信息保存到文件"""
        with open(filename, 'w', encoding='utf-8') as f:
            for student in self.students.values():
                f.write(f"{student.student_id},{student.name},{student.age},{student.gender},{student.major}\n")
        print(f"学生信息已保存到 {filename}")

    def load_from_file(self, filename="students.txt"):
        """从文件加载学生信息"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                for line in f:
                    data = line.strip().split(',')
                    if len(data) == 5:
                        student_id, name, age, gender, major = data
                        student_id = student_id.split(":")[1].strip()
                        name = name.split(":")[1].strip()
                        age = age.split(":")[1].strip()
                        gender = gender.split(":")[1].strip()
                        major = major.split(":")[1].strip()
                        self.add_student(student_id, name, int(age), gender, major)
            print(f"已从 {filename} 加载学生信息")
        except FileNotFoundError:
            print(f"文件 {filename} 不存在")


# 示例使用
if __name__ == "__main__":
    sms = StudentManagementSystem()

    # 从文件加载已有数据（如果存在）
    sms.load_from_file()

    # 添加学生
    sms.add_student("1001", "张三", 20, "男", "计算机科学")
    sms.add_student("1002", "李四", 21, "女", "软件工程")
    sms.add_student("1003", "王五", 19, "男", "人工智能")

    # 显示所有学生
    sms.list_all_students()

    # 查询学生
    student = sms.get_student("1001")
    if student:
        print(f"查询结果: {student}")

    # 更新学生信息
    sms.update_student("1002", age=22, major="数据科学")

    # 删除学生
    sms.delete_student("1003")

    # 再次显示所有学生
    sms.list_all_students()

    # 保存到文件
    sms.save_to_file()


