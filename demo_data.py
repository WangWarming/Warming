"""
演示数据生成器
创建各种类型的示例表格数据用于测试
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import json

def create_employee_data():
    """创建员工数据示例"""
    np.random.seed(42)
    random.seed(42)
    
    names = ['张三', '李四', '王五', '赵六', '孙七', '周八', '吴九', '郑十',
             '陈小明', '林小红', '黄小刚', '刘小丽', '杨小花', '朱小强']
    cities = ['北京', '上海', '广州', '深圳', '杭州', '南京', '成都', '武汉']
    departments = ['技术部', '销售部', '市场部', '人事部', '财务部', '运营部']
    
    n_records = 50
    
    data = {
        'ID': range(1, n_records + 1),
        '姓名': [random.choice(names) + str(i) for i in range(1, n_records + 1)],
        '年龄': np.random.randint(22, 60, n_records),
        '性别': np.random.choice(['男', '女'], n_records),
        '城市': np.random.choice(cities, n_records),
        '部门': np.random.choice(departments, n_records),
        '薪资': np.random.randint(6000, 50000, n_records),
        '入职日期': [(datetime.now() - timedelta(days=random.randint(30, 2000))).strftime('%Y-%m-%d') 
                    for _ in range(n_records)],
        '绩效评分': np.round(np.random.uniform(3.0, 5.0, n_records), 1)
    }
    
    df = pd.DataFrame(data)
    return df

def create_sales_data():
    """创建销售数据示例"""
    np.random.seed(42)
    
    products = ['iPhone', 'MacBook', 'iPad', 'Watch', 'AirPods']
    regions = ['华北', '华东', '华南', '华中', '西南', '西北', '东北']
    
    n_records = 100
    
    data = {
        '订单ID': [f'ORD{str(i).zfill(6)}' for i in range(1, n_records + 1)],
        '产品名称': np.random.choice(products, n_records),
        '销售区域': np.random.choice(regions, n_records),
        '销售数量': np.random.randint(1, 100, n_records),
        '单价': np.random.randint(1000, 20000, n_records),
        '销售金额': 0,  # 将在下面计算
        '销售日期': [(datetime.now() - timedelta(days=random.randint(1, 365))).strftime('%Y-%m-%d') 
                    for _ in range(n_records)],
        '销售员': [f'销售员{i}' for i in np.random.randint(1, 20, n_records)]
    }
    
    df = pd.DataFrame(data)
    df['销售金额'] = df['销售数量'] * df['单价']
    
    return df

def create_financial_data():
    """创建财务数据示例"""
    np.random.seed(42)
    
    months = pd.date_range('2023-01-01', '2023-12-31', freq='M')
    
    data = {
        '月份': [m.strftime('%Y-%m') for m in months],
        '收入': np.random.randint(500000, 2000000, len(months)),
        '成本': np.random.randint(300000, 1200000, len(months)),
        '利润': 0,  # 将在下面计算
        '利润率': 0,  # 将在下面计算
        '员工数量': np.random.randint(50, 200, len(months)),
        '客户数量': np.random.randint(1000, 5000, len(months))
    }
    
    df = pd.DataFrame(data)
    df['利润'] = df['收入'] - df['成本']
    df['利润率'] = np.round((df['利润'] / df['收入']) * 100, 2)
    
    return df

def save_demo_files():
    """保存演示文件"""
    
    # 创建demo_files目录
    import os
    demo_dir = 'demo_files'
    os.makedirs(demo_dir, exist_ok=True)
    
    # 员工数据
    employee_df = create_employee_data()
    employee_df.to_csv(f'{demo_dir}/员工数据.csv', index=False, encoding='utf-8')
    employee_df.to_excel(f'{demo_dir}/员工数据.xlsx', index=False)
    
    # 销售数据
    sales_df = create_sales_data()
    sales_df.to_csv(f'{demo_dir}/销售数据.csv', index=False, encoding='utf-8')
    sales_df.to_excel(f'{demo_dir}/销售数据.xlsx', index=False)
    
    # 财务数据
    financial_df = create_financial_data()
    financial_df.to_csv(f'{demo_dir}/财务数据.csv', index=False, encoding='utf-8')
    financial_df.to_excel(f'{demo_dir}/财务数据.xlsx', index=False)
    
    # JSON格式示例
    sample_json = {
        "用户数据": [
            {"用户ID": 1, "用户名": "user001", "注册日期": "2023-01-15", "活跃度": 85},
            {"用户ID": 2, "用户名": "user002", "注册日期": "2023-02-20", "活跃度": 92},
            {"用户ID": 3, "用户名": "user003", "注册日期": "2023-03-10", "活跃度": 78}
        ]
    }
    
    with open(f'{demo_dir}/用户数据.json', 'w', encoding='utf-8') as f:
        json.dump(sample_json, f, ensure_ascii=False, indent=2)
    
    print(f"演示文件已保存到 {demo_dir}/ 目录")
    print("包含文件:")
    for file in os.listdir(demo_dir):
        print(f"  - {file}")

if __name__ == "__main__":
    save_demo_files()