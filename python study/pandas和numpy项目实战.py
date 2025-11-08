import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# 设置随机种子以便复现
np.random.seed(42)

# 1.数据准备
########################################################################################################################
# 模拟数据生成
def generate_ecommerce_data(num_customers=1000, num_products=50, num_orders=5000):
    # 生成客户数据
    customer_ids = [f'CUST_{i:04d}' for i in range(1, num_customers + 1)]
    customer_df = pd.DataFrame({
        'customer_id': customer_ids,
        'age': np.random.randint(18, 70, size=num_customers),
        'gender': np.random.choice(['M', 'F'], size=num_customers),
        'join_date': pd.to_datetime(np.random.choice(pd.date_range('2018-01-01', '2023-01-01'), num_customers))
    })

    # 生成产品数据
    product_ids = [f'PROD_{i:03d}' for i in range(1, num_products + 1)]
    categories = ['Electronics', 'Clothing', 'Home', 'Beauty', 'Sports']
    product_df = pd.DataFrame({
        'product_id': product_ids,
        'category': np.random.choice(categories, size=num_products, p=[0.3, 0.2, 0.2, 0.2, 0.1]), #类别
        'price': np.round(np.random.uniform(10, 500, size=num_products), 2),
        'cost': np.round(np.random.uniform(5, 300, size=num_products), 2)  #成本
    })

    # 生成订单数据
    order_dates = pd.to_datetime(np.random.choice(pd.date_range('2023-01-01', '2023-12-31'), num_orders))
    order_df = pd.DataFrame({
        'order_id': [f'ORD_{i:05d}' for i in range(1, num_orders + 1)],
        'customer_id': np.random.choice(customer_ids, size=num_orders),
        'order_date': order_dates,
        'payment_method': np.random.choice(['Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer'],
                                           size=num_orders, p=[0.5, 0.3, 0.15, 0.05])
    })

    # 生成订单详情
    order_items = []
    for order_id in order_df['order_id']:
        num_items = np.random.randint(1, 6)
        products = np.random.choice(product_ids, size=num_items, replace=False)
        quantities = np.random.randint(1, 5, size=num_items)    #数量
        for prod, qty in zip(products, quantities):
            order_items.append({
                'order_id': order_id,
                'product_id': prod,
                'quantity': qty
            })

    order_items_df = pd.DataFrame(order_items)
    return customer_df, product_df, order_df, order_items_df


# # 生成数据
customer_df, product_df, order_df, order_detail_df = generate_ecommerce_data()

# 合并数据
merged_df = order_df.merge(order_detail_df, on='order_id')
merged_df = merged_df.merge(product_df, on='product_id')
merged_df = merged_df.merge(customer_df, on='customer_id')

# # 计算销售额
merged_df['revenue'] = merged_df['price'] * merged_df['quantity']
merged_df['profit'] = (merged_df['price'] - merged_df['cost']) * merged_df['quantity']

 # 2.数据探索与清洗
 #############################################################################################
# 查看数据概览
# print("数据概览:")
# print(merged_df.info())

# # 检查缺失值
# print("\n缺失值检查:")
# print(merged_df.isnull().sum())

# 检查重复值
# print("\n重复值检查:")
# print(f"重复订单数: {merged_df.duplicated(subset=['order_id', 'product_id']).sum()}")   #subset=['order_id', 'product_id']

# 检查异常值
# print("\n价格异常值检查:")
# print(merged_df['price'].describe())

# 处理异常值 - 这里假设价格高于1000或低于1为异常值
# merged_df = merged_df[(merged_df['price'] >= 1) & (merged_df['price'] <= 1000)]

# 添加时间特征
merged_df['order_month'] = merged_df['order_date'].dt.to_period('M')   #月份周期
merged_df['order_day'] = merged_df['order_date'].dt.day
merged_df['order_weekday'] = merged_df['order_date'].dt.weekday  #星期几
merged_df['order_hour'] = merged_df['order_date'].dt.hour        #小时
# #merged_df.to_csv("data.csv")
# print(merged_df)

# 3.探索性数据分析(EDA)
#############################################################################################
# 设置可视化风格
sns.set_style('whitegrid')

# 销售额随时间变化
# monthly_sales = merged_df.groupby('order_month')['revenue'].sum().reset_index()                   #revenue：收入
# monthly_sales['order_month'] = monthly_sales['order_month'].astype(str)
#
# plt.figure(figsize=(14, 6))
# sns.lineplot(data=monthly_sales, x='order_month', y='revenue', marker='o')
# plt.title('Monthly Sales Trend (2023)')
# plt.xlabel('Month')
# plt.ylabel('Total Revenue')
# plt.xticks(rotation=45)     ## 旋转45度
# plt.tight_layout()
# plt.show()

# 按类别分析销售额
# plt.figure(figsize=(10, 6))
# category_sales = merged_df.groupby('category')['revenue'].sum().sort_values(ascending=True)
# sns.barplot(x=category_sales.index, y=category_sales.values, palette='viridis')   #使用了 Seaborn的barplot() 函数来绘制一个水平条形图（因为 x 和 y 分别代表数值和类别）， palette参数用于控制条形图的颜色方案
# plt.title('Revenue by Product Category')
# plt.xlabel('Category')
# plt.ylabel('Total Revenue')
# plt.show()

# 支付方式分析
# plt.figure(figsize=(8, 5))
# payment_counts = merged_df['payment_method'].value_counts()
# print(payment_counts)
# plt.pie(payment_counts, labels=payment_counts.index, autopct='%1.1f%%',
#         colors=sns.color_palette('pastel'), startangle=90)     #plt.pie:饼图, payment_counts.index:支付方式，   %1.1f%%：一位小数， pastel：柔和配色，  startangle=90：起始角度（从90度开始绘制）
# plt.title('Payment Method Distribution')
# plt.show()

# 客户年龄分布
# plt.figure(figsize=(10, 6))
# sns.histplot(merged_df['age'], bins=20, color='skyblue')   #histplot:直方图, bins=20:将数据分成20个区间（柱子）
# plt.title('Customer Age Distribution')
# plt.xlabel('Age')
# plt.ylabel('Count')
# plt.show()

# 热销产品分析
# top_products = merged_df.groupby('product_id')['quantity'].sum().sort_values(ascending=False).head(10)
# plt.figure(figsize=(10, 6))
# sns.barplot(x=top_products.values, y=top_products.index, palette='rocket')   #绘制条形图
# plt.title('Top 10 Products by Quantity Sold')
# plt.xlabel('Total Quantity Sold')
# plt.ylabel('Product ID')
# plt.show()

# 4.RFM客户分析  RFM (Recency（最近）, Frequency(频率), Monetary（货币）), 从 收入（Monetary）、消费频率（Frequency）、最近一次消费（Recency）
#############################################################################################
# 设置分析日期 (假设今天是2023-12-31)
analysis_date = pd.to_datetime('2023-12-31')

# 计算RFM指标
rfm_df = merged_df.groupby('customer_id').agg({
    'order_date': lambda x: (analysis_date - x.max()).days,  # Recency  #最近一次购买距离分析日期的天数,x是一个包含某个客户所有订单日期的 Series, .max() 会找出这个客户最近一次（最新）的订单日期
    'order_id': 'nunique',  # Frequency     #唯一订单数量（即客户下单的次数
    'revenue': 'sum'        # Monetary
}).reset_index()
rfm_df.columns = ['customer_id', 'recency', 'frequency', 'monetary']

#计算RFM分数 (使用分位数法)
rfm_df['r_score'] = pd.qcut(rfm_df['recency'], q=4, labels=[4, 3, 2, 1])    #q=4:分成4等份，然后数据排序，为每个区间分配标签 [4, 3, 2, 1]（Recency越小，分数越高）
rfm_df['f_score'] = pd.qcut(rfm_df['frequency'], q=4, labels=[1, 2, 3, 4])
rfm_df['m_score'] = pd.qcut(rfm_df['monetary'], q=4, labels=[1, 2, 3, 4])

# 转换为数值类型
rfm_df['r_score'] = rfm_df['r_score'].astype(int)
rfm_df['f_score'] = rfm_df['f_score'].astype(int)
rfm_df['m_score'] = rfm_df['m_score'].astype(int)

# 计算RFM总分
rfm_df['rfm_score'] = rfm_df['r_score'] + rfm_df['f_score'] + rfm_df['m_score']

# RFM分段
def rfm_segment(row):
    if row['rfm_score'] >= 10:
        return 'Champions'   #冠军
    elif row['rfm_score'] >= 8:
        return 'Loyal Customers'  #忠实的顾客
    elif row['rfm_score'] >= 6:
        return 'Potential Loyalists'  #潜在的支持者
    elif row['rfm_score'] >= 4:
        return 'New Customers'
    elif row['rfm_score'] >= 3:
        return 'At Risk Customers'
    else:
        return 'Lost Customers'


rfm_df['rfm_segment'] = rfm_df.apply(rfm_segment, axis=1)

# 可视化RFM分群
# plt.figure(figsize=(10, 6))
# segment_counts = rfm_df['rfm_segment'].value_counts()
# sns.barplot(x=segment_counts.values, y=segment_counts.index, palette='viridis')   ##绘制条形图
# plt.title('Customer Segmentation by RFM Score')
# plt.xlabel('Number of Customers')
# plt.ylabel('RFM Segment')
# plt.show()

# 合并RFM数据到主数据集
merged_df = merged_df.merge(rfm_df[['customer_id', 'rfm_segment']], on='customer_id')


# 5.销售趋势与预测
######################################################################################
# # 按周分析销售趋势
# weekly_sales = merged_df.set_index('order_date')['revenue'].resample('W').sum()
#
# plt.figure(figsize=(14, 6))
# weekly_sales.plot()
# plt.title('Weekly Sales Trend (2023)')
# plt.xlabel('Date')
# plt.ylabel('Total Revenue')
# plt.grid(True)
# plt.show()

# 按小时分析订单量
# hourly_orders = merged_df.groupby('order_hour')['order_id'].nunique()
#
# plt.figure(figsize=(10, 6))
# sns.barplot(x=hourly_orders.index, y=hourly_orders.values, color='skyblue')
# plt.title('Order Count by Hour of Day')
# plt.xlabel('Hour of Day')
# plt.ylabel('Number of Orders')
# plt.show()

# 按星期分析销售
# weekday_sales = merged_df.groupby('order_weekday')['revenue'].sum()
# weekday_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
#
# plt.figure(figsize=(10, 6))
# sns.barplot(x=weekday_names, y=weekday_sales.values, palette='coolwarm')
# plt.title('Sales by Day of Week')
# plt.xlabel('Day of Week')
# plt.ylabel('Total Revenue')
# plt.show()
