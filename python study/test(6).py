#############################################################################################
# 事务控制
# -- 开始事务
# start transaction

# -- 回滚事务
# rollback;

# -- 提交事务
# commit语句


# 1. pip install pymysql
# 2. pip install mysqlclient
# 3. pip install sqlalchemy
#############################################################################################

# import pymysql
# connection = pymysql.connect(
#     host='localhost',      # 数据库地址
#     user='root',          # 用户名
#     password='123456',    # 密码
#     database='tmp',   # 数据库名
#     charset='utf8mb4',    # 字符集
#     cursorclass=pymysql.cursors.DictCursor  # 返回字典格式的结果
# )

# 创建游标对象
# cursor = connection.cursor()

# #添加数据
# ################################################################
# try:
#     sql = "insert into rou2 (id, city) VALUES (%s, %s)"
#
#     # # 插入单条数据
#     # cursor.execute(sql, (5, "成都"))
#
#     # # 插入多条数据
#     data = [(num+6, f"北京_{num+6}") for num in range(100000)]
#     cursor.executemany(sql, data)
#
#     # 提交事务
#     connection.commit()
#     print("插入数据成功")
# except Exception as e:
#     # 回滚事务
#     connection.rollback()
#     print(f"插入数据失败: {e}")


# 查询数据
######################################################################
# try:
#     # 查询所有数据
#     sql = "SELECT * FROM rou2"
#     cursor.execute(sql)
#     results = cursor.fetchall()  # 获取所有记录
#     for row in results:
#         print(row)  # 每行是一个字典（因为设置了 cursorclass=DictCursor）
#
#     # 查询范围数据
#     sql = "SELECT * FROM rou2 WHERE id between 1 and 100"
#     cursor.execute(sql)
#     result = cursor.fetchall()  # 获取多条记录
#     print(result)
#
#     # 查询单条数据
#     sql = "SELECT * FROM rou2 WHERE id=%s"
#     cursor.execute(sql, (10,))
#     result = cursor.fetchone()  # 获取一条记录
#     print(result)
# except Exception as e:
#     print(f"查询数据失败: {e}")

#更新数据
#######################################################################
# try:
#     sql = "UPDATE rou2 SET city=%s WHERE id=%s"
#     cursor.execute(sql, ("新疆", 10))
#     connection.commit()
#     print("更新数据成功！")
# except Exception as e:
#     connection.rollback()
#     print(f"更新数据失败: {e}")


#删除数据
#######################################################################
# try:
#     sql = "DELETE FROM rou2 WHERE id=%s"
#     cursor.execute(sql, (11,))
#     connection.commit()
#     print("删除数据成功！")
# except Exception as e:
#     connection.rollback()
#     print(f"删除数据失败: {e}")


#用户登录，注册功能
#####################################################################
# import pymysql
#
#
# class MysqlDatabase:
#     def __init__(self):
#         self.connection = pymysql.connect(
#                 host='localhost',      # 数据库地址
#                 user='root',          # 用户名
#                 password='123456',    # 密码
#                 database='tmp',   # 数据库名
#                 charset='utf8mb4',    # 字符集
#                 cursorclass=pymysql.cursors.DictCursor  # 返回字典格式的结果
#             )
#         self.cursor = self.connection.cursor()
#
#     def login(self, username, password):
#         query_sql = "SELECT * FROM user WHERE username=%s"
#         self.cursor.execute(query_sql, (username,))
#         result = self.cursor.fetchone()
#         if result:
#             database_password = result["password"]
#             if password == database_password:
#                 print("用户认证成功")
#             else:
#                 print("密码输入错误")
#         else:
#             print("用户名不存在")
#
#     def register(self, username, password):
#         query_sql = "SELECT * FROM user WHERE username=%s"
#         insert_sql = "insert into user (username, password) VALUES (%s, %s)"
#         self.cursor.execute(query_sql, (username,))
#         result = self.cursor.fetchone()
#         if result:
#             print("用户已经存在，无需注册，直接登录就可以了")
#         else:
#             self.cursor.execute(insert_sql, (username, password))
#             self.connection.commit()
#             print("用户已经注册成功")
#
#
# mysql_database = MysqlDatabase()
# # mysql_database.login("jame","111111")
# mysql_database.register("jame1", "123456")








