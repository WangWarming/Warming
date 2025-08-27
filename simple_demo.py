"""
简化的演示数据生成器 - 不使用pandas
"""

import csv
import json
import os
from datetime import datetime, timedelta
import random

def create_demo_files():
    """创建演示文件"""
    
    # 创建demo_files目录
    demo_dir = 'demo_files'
    os.makedirs(demo_dir, exist_ok=True)
    
    # 员工数据 CSV
    employee_data = [
        ['ID', '姓名', '年龄', '性别', '城市', '部门', '薪资', '入职日期', '绩效评分'],
        [1, '张三', 28, '男', '北京', '技术部', 15000, '2022-03-15', 4.5],
        [2, '李四', 32, '女', '上海', '销售部', 12000, '2021-06-10', 4.2],
        [3, '王五', 26, '男', '广州', '市场部', 10000, '2023-01-20', 4.0],
        [4, '赵六', 35, '女', '深圳', '技术部', 18000, '2020-08-05', 4.8],
        [5, '孙七', 29, '男', '杭州', '人事部', 13000, '2022-11-12', 4.3]
    ]
    
    with open(f'{demo_dir}/员工数据.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(employee_data)
    
    # 销售数据 CSV
    sales_data = [
        ['订单ID', '产品名称', '销售区域', '销售数量', '单价', '销售金额', '销售日期', '销售员'],
        ['ORD000001', 'iPhone', '华北', 10, 8000, 80000, '2023-05-15', '销售员A'],
        ['ORD000002', 'MacBook', '华东', 5, 15000, 75000, '2023-05-16', '销售员B'],
        ['ORD000003', 'iPad', '华南', 20, 4000, 80000, '2023-05-17', '销售员C'],
        ['ORD000004', 'AirPods', '华中', 50, 1500, 75000, '2023-05-18', '销售员D'],
        ['ORD000005', 'Watch', '西南', 15, 3000, 45000, '2023-05-19', '销售员E']
    ]
    
    with open(f'{demo_dir}/销售数据.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(sales_data)
    
    # 财务数据 CSV
    financial_data = [
        ['月份', '收入', '成本', '利润', '利润率', '员工数量', '客户数量'],
        ['2023-01', 1500000, 900000, 600000, 40.0, 120, 3500],
        ['2023-02', 1200000, 800000, 400000, 33.3, 115, 3200],
        ['2023-03', 1800000, 1100000, 700000, 38.9, 125, 3800],
        ['2023-04', 1600000, 950000, 650000, 40.6, 130, 4000],
        ['2023-05', 2000000, 1200000, 800000, 40.0, 135, 4200]
    ]
    
    with open(f'{demo_dir}/财务数据.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(financial_data)
    
    # JSON格式示例
    user_data = {
        "用户数据": [
            {"用户ID": 1, "用户名": "user001", "注册日期": "2023-01-15", "活跃度": 85, "消费金额": 5600},
            {"用户ID": 2, "用户名": "user002", "注册日期": "2023-02-20", "活跃度": 92, "消费金额": 8900},
            {"用户ID": 3, "用户名": "user003", "注册日期": "2023-03-10", "活跃度": 78, "消费金额": 3400},
            {"用户ID": 4, "用户名": "user004", "注册日期": "2023-04-05", "活跃度": 88, "消费金额": 7200},
            {"用户ID": 5, "用户名": "user005", "注册日期": "2023-05-12", "活跃度": 95, "消费金额": 12000}
        ]
    }
    
    with open(f'{demo_dir}/用户数据.json', 'w', encoding='utf-8') as f:
        json.dump(user_data, f, ensure_ascii=False, indent=2)
    
    # TSV格式示例
    tsv_data = [
        ['产品ID', '产品名称', '分类', '库存数量', '价格', '供应商'],
        ['P001', '智能手机', '电子产品', 150, 3999, '供应商A'],
        ['P002', '笔记本电脑', '电子产品', 80, 8999, '供应商B'],
        ['P003', '无线耳机', '配件', 200, 299, '供应商C'],
        ['P004', '充电器', '配件', 300, 99, '供应商D'],
        ['P005', '数据线', '配件', 500, 29, '供应商E']
    ]
    
    with open(f'{demo_dir}/产品库存.tsv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerows(tsv_data)
    
    print(f"演示文件已保存到 {demo_dir}/ 目录")
    print("包含文件:")
    for file in sorted(os.listdir(demo_dir)):
        print(f"  - {file}")
    print("\n这些文件可用于测试表格解析功能")

if __name__ == "__main__":
    create_demo_files()