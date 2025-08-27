"""
表格解析器 - 核心模块
支持多种格式的表格文件解析和数据处理
"""

import pandas as pd
import json
from typing import Dict, List, Any, Optional, Union
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TableParser:
    """表格解析器类"""
    
    def __init__(self):
        self.supported_formats = ['.csv', '.xlsx', '.xls', '.json', '.tsv']
    
    def parse_file(self, file_path: Union[str, Path]) -> Dict[str, Any]:
        """
        解析表格文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            包含解析结果的字典
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        file_ext = file_path.suffix.lower()
        
        if file_ext not in self.supported_formats:
            raise ValueError(f"不支持的文件格式: {file_ext}")
        
        try:
            if file_ext == '.csv':
                df = pd.read_csv(file_path, encoding='utf-8')
            elif file_ext in ['.xlsx', '.xls']:
                df = pd.read_excel(file_path)
            elif file_ext == '.tsv':
                df = pd.read_csv(file_path, sep='\t', encoding='utf-8')
            elif file_ext == '.json':
                df = pd.read_json(file_path)
            else:
                raise ValueError(f"未实现的文件格式处理: {file_ext}")
            
            return self._analyze_dataframe(df)
            
        except Exception as e:
            logger.error(f"解析文件失败 {file_path}: {str(e)}")
            raise
    
    def _analyze_dataframe(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        分析DataFrame并提取关键信息
        
        Args:
            df: pandas DataFrame
            
        Returns:
            分析结果字典
        """
        analysis = {
            'basic_info': {
                'rows': len(df),
                'columns': len(df.columns),
                'column_names': df.columns.tolist(),
                'shape': df.shape
            },
            'data_types': {
                col: str(dtype) for col, dtype in df.dtypes.items()
            },
            'missing_values': {
                col: df[col].isnull().sum() for col in df.columns
            },
            'sample_data': df.head(5).to_dict('records'),
            'statistics': {},
            'data_preview': df.to_dict('records')[:10]  # 前10行数据预览
        }
        
        # 数值列统计信息
        numeric_columns = df.select_dtypes(include=['number']).columns
        if len(numeric_columns) > 0:
            analysis['statistics'] = df[numeric_columns].describe().to_dict()
        
        # 检测可能的关键字段
        analysis['key_insights'] = self._extract_key_insights(df)
        
        return analysis
    
    def _extract_key_insights(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        提取表格的关键洞察
        
        Args:
            df: pandas DataFrame
            
        Returns:
            关键洞察字典
        """
        insights = {
            'potential_id_columns': [],
            'date_columns': [],
            'categorical_columns': [],
            'numeric_columns': [],
            'high_cardinality_columns': [],
            'columns_with_nulls': []
        }
        
        for col in df.columns:
            # 检测可能的ID列
            if 'id' in col.lower() or df[col].is_unique:
                insights['potential_id_columns'].append(col)
            
            # 检测日期列
            if 'date' in col.lower() or 'time' in col.lower():
                insights['date_columns'].append(col)
            
            # 检测分类列
            if df[col].dtype == 'object' and df[col].nunique() < len(df) * 0.5:
                insights['categorical_columns'].append(col)
            
            # 检测数值列
            if pd.api.types.is_numeric_dtype(df[col]):
                insights['numeric_columns'].append(col)
            
            # 检测高基数列
            if df[col].nunique() > len(df) * 0.8:
                insights['high_cardinality_columns'].append(col)
            
            # 检测有缺失值的列
            if df[col].isnull().any():
                insights['columns_with_nulls'].append(col)
        
        return insights
    
    def format_for_llm(self, analysis_result: Dict[str, Any]) -> str:
        """
        将分析结果格式化为适合大模型处理的文本
        
        Args:
            analysis_result: 表格分析结果
            
        Returns:
            格式化的文本描述
        """
        basic_info = analysis_result['basic_info']
        insights = analysis_result['key_insights']
        
        formatted_text = f"""
表格基本信息：
- 行数：{basic_info['rows']}
- 列数：{basic_info['columns']}
- 列名：{', '.join(basic_info['column_names'])}

数据类型分析：
{json.dumps(analysis_result['data_types'], indent=2, ensure_ascii=False)}

关键洞察：
- 可能的ID列：{', '.join(insights['potential_id_columns']) if insights['potential_id_columns'] else '无'}
- 日期列：{', '.join(insights['date_columns']) if insights['date_columns'] else '无'}
- 分类列：{', '.join(insights['categorical_columns']) if insights['categorical_columns'] else '无'}
- 数值列：{', '.join(insights['numeric_columns']) if insights['numeric_columns'] else '无'}

缺失值情况：
{json.dumps(analysis_result['missing_values'], indent=2, ensure_ascii=False)}

样本数据（前5行）：
{json.dumps(analysis_result['sample_data'], indent=2, ensure_ascii=False)}
"""
        
        return formatted_text.strip()


def demo_usage():
    """演示使用方法"""
    parser = TableParser()
    
    # 创建示例数据进行测试
    sample_data = {
        'ID': [1, 2, 3, 4, 5],
        '姓名': ['张三', '李四', '王五', '赵六', '孙七'],
        '年龄': [25, 30, 35, 40, 45],
        '城市': ['北京', '上海', '广州', '深圳', '杭州'],
        '薪资': [8000, 12000, 15000, 18000, 20000],
        '入职日期': ['2020-01-15', '2019-06-10', '2018-03-20', '2017-11-05', '2016-08-30']
    }
    
    # 保存为CSV文件进行测试
    df = pd.DataFrame(sample_data)
    test_file = '/tmp/test_data.csv'
    df.to_csv(test_file, index=False, encoding='utf-8')
    
    try:
        result = parser.parse_file(test_file)
        formatted_text = parser.format_for_llm(result)
        
        print("=" * 50)
        print("表格解析结果：")
        print("=" * 50)
        print(formatted_text)
        print("=" * 50)
        
        return result
    except Exception as e:
        print(f"演示失败: {e}")
        return None


if __name__ == "__main__":
    demo_usage()