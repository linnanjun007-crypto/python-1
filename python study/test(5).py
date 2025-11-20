# -- 分组
# select id, count(*) from table_name group by id;   #根据id分组,统计id以及对应的数量

# -- 分组后过滤
# select id, avg(age) from table_name  group by id  having avg(age) > 25;

# 内连接（INNER JOIN）：返回两表匹配的行
# select * from table_name1 inner join table_name2 on table_name1.id = table_name2.id;

# 左外连接（LEFT JOIN）：返回左表所有行 + 右表匹配行（不匹配则为NULL）
# select * from table_name1  left join table_name2 on table_name1.id = table_name2.id;

# 右外连接（RIGHT JOIN）：返回右表所有行 + 左表匹配行（不匹配则为NULL）
# select * from table_name1 right join table_name2 on table_name1.id = table_name2.id

# -- 子查询
# select name from table_name1 where id in  (select id from table_name2);

# -- 分页
# select * from table_name limit 3 offset 2;     #从第二个开始,查询3条数据

# 索引操作，
#################################################################
# mysql索引类似于书籍的目录，能够帮助数据库系统快速定位到表中的特定数据。
# 普通索引
# 复合索引
# 主键索引
# 唯一索引

# 主键索引 ≈ 唯一索引 > 普通索引  #查询速度

# 特性  	    主键索引 (PRIMARY KEY)	唯一索引 (UNIQUE INDEX)	       普通索引 (INDEX)
# 唯一性	    必须唯一，且不允许NULL值	必须唯一，但允许NULL值	           允许重复值和NULL值
# 数量限制	每表只能有1个	            每表可以有多个                	   每表可以有多个
# NULL值	不允许	                允许(除非列定义为NOT NULL)	       允许
# 自动创建	自动创建唯一索引	        是独立索引类型	                   是独立索引类型

# create index id_x on table_name (id);     #普通索引

# create index many_x on table_name (id, age);   #复合索引

# create unique index idx on user (name);       #唯一索引

# alter table user add primary key (id);        #主键索引

# -- 删除索引
# drop index id_x on table_name;

# -- 查看索引
# show index from table_name


# 用户和权限管理
########################################################################################
# -- 查看当前用户
# select user()

# -- 查看所有用户
# select * from mysql.user;

# -- 创建用户
# create user 'test'@'localhost' identified by '123456';

# -- 删除用户
# drop user 'test'@'localhost';

# -- 授予权限
# grant all privileges on database_name.* to 'test'@'localhost';

# -- 撤销权限
# revoke all privileges on database_name.* from 'test'@'localhost';
