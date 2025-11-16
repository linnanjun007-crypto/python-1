# 数据库操作
#################################################################
# -- 显示所有数据库
# show databases;

# -- 创建数据库
# create database database_name;

# -- 删除数据库
# drop database database_name;

# -- 选择数据库
# use database_name;

# 表操作
#################################################################
# -- 显示所有表
# show tables;


# -- 创建表
# create table table_name (
#     name varchar(10),
#     id int
# );

# -- 删除表
# drop table table_name;

# -- 查看表结构
# desc table_name;     Key: PRI:主键索引，UNI：唯一索引， MUL：普通索引， “”该列没有索引, Extra:额外信息


# -- 修改表结构
# alter table table_name add age varchar(10);             #添加新列
# alter table table_name drop column age;                 #删除列
# alter table table_name modify column name varchar(50);   #修改列的属性
# alter table table_name rename to new_table_name;        #改表的名字

# 数据操作 (CRUD)
#################################################################
# -- 插入数据
# insert into table_name (id, name) values (1, "jame");

# -- 查询数据
# select * from table_name where name = "jame";
# select * from table_name;     #查询所有的数据

# -- 更新数据
# update table_name set id=3, name="sherry" where id = 1;

# -- 删除数据
# delete from table_name where id=2;

# -- 排序
# select * from table_name order by id desc;    #asc:正序, desc:倒序

# DISTINCT：去重
# select distinct age from table_name;

# -- 聚合函数
# count(), sum(), avg(), max(), min()
# select sum(age) from table_name;