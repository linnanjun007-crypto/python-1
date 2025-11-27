# #需求：使用机器学习预测房价
# #需要使用sklearn机器学习的库
# import numpy as np
# import pandas as pd
# from sklearn.metrics import mean_squared_error, r2_score    #mean_squared_error： 计算均方误差， r2_score：计算决定系数
# from sklearn.model_selection import train_test_split
# from sklearn.model_selection import GridSearchCV    #网格搜索交叉验证，用于超参数调优
# from sklearn.preprocessing import StandardScaler                 #数据标准化的预处理
# import matplotlib.pyplot as plt
# from sklearn.linear_model import LinearRegression, Ridge, Lasso   #LinearRegression： 普通最小二乘线性回归， Ridge：L2正则化的线性回归（岭回归）， Lasso：L1正则化的线性回归。
# from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor  #RandomForestRegressor：随机森林回归， GradientBoostingRegressor：梯度提升回归
#
# # 设置中文字体
# plt.rcParams['font.sans-serif'] = ['SimHei']  # 使用黑体
# plt.rcParams['axes.unicode_minus'] = False  # 解决负号'-'显示为方块的问题
#
# num_samples = 50
#
#
# # 模拟特征
# house_size = np.random.normal(150, 50, num_samples)  # 房屋面积(平方米)   loc:均值, scale:标准差
# bedrooms = np.random.randint(1, 6, num_samples)  # 卧室数量
# distance_to_center = np.random.uniform(1, 20, num_samples)  # 到市中心距离(公里)
# age = np.random.randint(0, 50, num_samples)  # 房龄(年)
# school_quality = np.random.uniform(1, 10, num_samples)  # 学校质量评分
#
# # 生成房价(目标变量) - 基于特征的线性组合加上一些噪声
# base_price = 500000  # 基础价格
# price = (base_price + house_size * 3000 + bedrooms * 100000 - distance_to_center * 20000 - age * 5000 + school_quality * 30000)
#
# # 创建DataFrame
# data = pd.DataFrame({
#     'HouseSize': house_size,
#     'Bedrooms': bedrooms,
#     'DistanceToCenter': distance_to_center,
#     'Age': age,
#     'SchoolQuality': school_quality,
#     'Price': price
# })
#
# # 2. 数据清洗
# null_num = data.isnull().sum()
# duplicated_num = data.duplicated().sum()
#
# # 4. 数据划分
# X = data.drop('Price', axis=1)        #X 包含所有特征
# y = data['Price']                      #y 只包含目标变量'Price'列
#
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42)    #random_state:设置随机种子确保每次分割结果一致
#
# # 特征标准化
# scaler = StandardScaler()   #数据按比例缩放，使之落入一个特定的区间（通常是均值为0，标准差为1的标准正态分布
# X_train_scaled = scaler.fit_transform(X_train)
# X_test_scaled = scaler.transform(X_test)
#
# # 5. 模型选择 - 尝试多种回归模型
# models = {
#     '线性回归': LinearRegression(),
#     '岭回归': Ridge(alpha=1.0),
#     'Lasso回归': Lasso(alpha=0.1),
#     '随机森林': RandomForestRegressor(n_estimators=100, random_state=42),
#     '梯度提升': GradientBoostingRegressor(n_estimators=100, random_state=42)
# }
#
# # 6. 模型训练与评估
# results = {}
# for name, model in models.items():
#     # 训练模型
#     model.fit(X_train_scaled, y_train)
#     print(f"{model}模型s已经训练好了")
#
#     # 预测
#     y_pred = model.predict(X_test_scaled)
#
#     # 评估
#     mse = mean_squared_error(y_test, y_pred)   #均方误差:衡量模型预测值与真实值之间的平均平方误差，值越小表示模型越好
#     r2 = r2_score(y_test, y_pred)              #决定系数:   越接近1表示模型越好
#
#     results[name] = {
#         'MSE': mse,
#         'R2': r2
#     }
#
# # 7. 模型调优 - 以随机森林为例
# # 定义参数网格
# param_grid = {
#     'n_estimators': [50, 100, 200],             #随机森林中决策树的数量（默认100）
#     'max_depth': [None, 10, 20],                #单棵树的最大深度（None 表示不限制
#     'min_samples_split': [2, 5, 10]             #节点分裂所需的最小样本数
# }
#
# # 网格搜索
# rf = RandomForestRegressor(random_state=42)  #随机森林的算法模型
# grid_search = GridSearchCV(                  #通过交叉验证评估所有参数组合，选择最优参数
#     estimator=rf,                            # 待调优的模型
#     param_grid=param_grid,                   # 参数网格
#     cv=5,                                    # 5折交叉验证
#     scoring='neg_mean_squared_error'         # 评估指标（负均方误差）
# )
# grid_search.fit(X_train_scaled, y_train)     #在训练集上搜索最佳参数
#
# # 最佳参数
# print("\n随机森林最佳参数:", grid_search.best_params_)
#
# # 使用最佳模型
# best_rf = grid_search.best_estimator_
# y_pred_rf = best_rf.predict(X_test_scaled)
# mse_rf = mean_squared_error(y_test, y_pred_rf)   #计算MSE
# r2_rf = r2_score(y_test, y_pred_rf)              # 计算R²
# print("\n调优后随机森林性能:")
# print(f"MSE: {mse_rf:,.2f}")
# print(f"R2分数: {r2_rf:.4f}")
#
# # 8. 预测应用
# # 假设有新数据需要预测
# new_data = np.array([[120, 3, 5, 10, 8]])  # 120平米, 3卧室, 5公里, 10年房龄, 8分学校
# new_data_scaled = scaler.transform(new_data)
#
# # 使用最佳模型预测
# predicted_price = best_rf.predict(new_data_scaled)
# print(f"\n预测房价: ${predicted_price[0]:,.2f}")
#
# # 9. 结果可视化
# # 真实值 vs 预测值对比
# plt.figure(figsize=(10, 6))
# plt.scatter(y_test, y_pred_rf, alpha=0.5)   #scatter:散点图
# plt.plot([y.min(), y.max()], [y.min(), y.max()], 'k--', lw=2)
# plt.xlabel('真实价格')
# plt.ylabel('预测价格')
# plt.title('真实价格 vs 预测价格')
# plt.show()



# import pandas as pd
#
# data = {
#     'A': [1, 2, 3, 4],
#     'B': [5, 6, 7, 8],
#     'C': [9, 10, 11, 12]
# }
# df = pd.DataFrame(data)

# sum_axis0 = df.sum(axis=0)
# print(sum_axis0)

# # 删除行
# df_dropped_rows = df.drop([0, 2], axis=0)  # 删除第0行和第2行
# print(df_dropped_rows)


# sum_axis1 = df.sum(axis=1)
# print(sum_axis1)

# df_dropped_cols = df.drop(['B', 'C'], axis=1)  # 删除B列和C列
# print(df_dropped_cols)
