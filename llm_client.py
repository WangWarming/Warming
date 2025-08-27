"""
大模型客户端 - 集成多种LLM API
支持OpenAI、Claude等主流大模型服务
"""

import os
import json
import logging
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import asyncio
from datetime import datetime

try:
    import openai
    from openai import OpenAI, AsyncOpenAI
except ImportError:
    openai = None

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class LLMResponse:
    """LLM响应数据类"""
    content: str
    model: str
    tokens_used: Optional[int] = None
    cost_estimate: Optional[float] = None
    timestamp: str = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()


class LLMClient:
    """大模型客户端类"""
    
    def __init__(self, 
                 api_key: Optional[str] = None,
                 base_url: Optional[str] = None,
                 model: str = "gpt-3.5-turbo"):
        """
        初始化LLM客户端
        
        Args:
            api_key: API密钥
            base_url: API基础URL
            model: 使用的模型名称
        """
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.base_url = base_url or os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
        self.model = model
        
        if not self.api_key:
            logger.warning("未设置API密钥，请确保环境变量OPENAI_API_KEY已配置")
        
        # 初始化OpenAI客户端
        if openai and self.api_key:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url
            )
            self.async_client = AsyncOpenAI(
                api_key=self.api_key,
                base_url=self.base_url
            )
        else:
            self.client = None
            self.async_client = None
            logger.warning("OpenAI客户端初始化失败，请检查依赖和配置")
    
    def analyze_table(self, table_data: str, 
                     analysis_type: str = "comprehensive") -> LLMResponse:
        """
        分析表格数据
        
        Args:
            table_data: 格式化的表格数据文本
            analysis_type: 分析类型 (comprehensive, summary, insights)
            
        Returns:
            LLM分析结果
        """
        prompts = {
            "comprehensive": self._get_comprehensive_prompt(),
            "summary": self._get_summary_prompt(),
            "insights": self._get_insights_prompt()
        }
        
        system_prompt = prompts.get(analysis_type, prompts["comprehensive"])
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"请分析以下表格数据：\n\n{table_data}"}
        ]
        
        return self._call_llm(messages)
    
    def _get_comprehensive_prompt(self) -> str:
        """获取综合分析提示词"""
        return """
你是一名专业的数据分析师。请对提供的表格数据进行全面分析，包括：

1. **数据概览**：
   - 表格的基本结构和规模
   - 数据质量评估（完整性、一致性）

2. **字段分析**：
   - 每个字段的含义和类型
   - 字段之间的潜在关系
   - 关键字段识别

3. **数据洞察**：
   - 数据分布特征
   - 异常值检测
   - 趋势和模式发现

4. **业务价值**：
   - 数据的潜在应用场景
   - 可以回答的业务问题
   - 进一步分析建议

请用清晰的结构化格式回答，使用中文，并提供具体的数据支撑。
"""
    
    def _get_summary_prompt(self) -> str:
        """获取摘要分析提示词"""
        return """
你是一名数据摘要专家。请简洁地总结表格数据的核心信息：

1. 数据规模和结构
2. 主要字段类型
3. 关键发现（3-5个要点）
4. 数据质量状况

请保持简洁明了，重点突出最重要的信息。
"""
    
    def _get_insights_prompt(self) -> str:
        """获取洞察分析提示词"""
        return """
你是一名业务洞察专家。请从业务角度分析表格数据：

1. **核心业务指标**：识别关键的业务度量
2. **趋势分析**：发现数据中的时间趋势或模式
3. **异常检测**：指出可能的异常数据点
4. **相关性分析**：识别字段间的业务关联
5. **行动建议**：基于数据提出业务改进建议

重点关注业务价值和可操作性建议。
"""
    
    def _call_llm(self, messages: List[Dict[str, str]]) -> LLMResponse:
        """
        调用LLM API
        
        Args:
            messages: 对话消息列表
            
        Returns:
            LLM响应
        """
        if not self.client:
            return LLMResponse(
                content="错误：LLM客户端未正确初始化，请检查API密钥配置",
                model=self.model
            )
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.1,
                max_tokens=2000
            )
            
            content = response.choices[0].message.content
            tokens_used = response.usage.total_tokens if response.usage else None
            
            return LLMResponse(
                content=content,
                model=self.model,
                tokens_used=tokens_used
            )
            
        except Exception as e:
            logger.error(f"LLM API调用失败: {str(e)}")
            return LLMResponse(
                content=f"API调用失败: {str(e)}",
                model=self.model
            )
    
    async def analyze_table_async(self, table_data: str, 
                                 analysis_type: str = "comprehensive") -> LLMResponse:
        """
        异步分析表格数据
        
        Args:
            table_data: 格式化的表格数据文本
            analysis_type: 分析类型
            
        Returns:
            LLM分析结果
        """
        if not self.async_client:
            return LLMResponse(
                content="错误：异步LLM客户端未正确初始化",
                model=self.model
            )
        
        prompts = {
            "comprehensive": self._get_comprehensive_prompt(),
            "summary": self._get_summary_prompt(),
            "insights": self._get_insights_prompt()
        }
        
        system_prompt = prompts.get(analysis_type, prompts["comprehensive"])
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"请分析以下表格数据：\n\n{table_data}"}
        ]
        
        try:
            response = await self.async_client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.1,
                max_tokens=2000
            )
            
            content = response.choices[0].message.content
            tokens_used = response.usage.total_tokens if response.usage else None
            
            return LLMResponse(
                content=content,
                model=self.model,
                tokens_used=tokens_used
            )
            
        except Exception as e:
            logger.error(f"异步LLM API调用失败: {str(e)}")
            return LLMResponse(
                content=f"异步API调用失败: {str(e)}",
                model=self.model
            )
    
    def custom_query(self, table_data: str, query: str) -> LLMResponse:
        """
        自定义查询表格数据
        
        Args:
            table_data: 格式化的表格数据文本
            query: 用户自定义问题
            
        Returns:
            LLM分析结果
        """
        system_prompt = """
你是一名专业的数据分析助手。用户将提供表格数据和具体问题，请基于数据准确回答问题。

回答要求：
1. 基于提供的数据回答，不要编造信息
2. 如果数据不足以回答问题，请明确说明
3. 提供具体的数据支撑
4. 使用清晰的中文表达
"""
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"表格数据：\n{table_data}\n\n问题：{query}"}
        ]
        
        return self._call_llm(messages)


def demo_llm_usage():
    """演示LLM使用方法"""
    print("=" * 50)
    print("LLM客户端演示")
    print("=" * 50)
    
    # 创建客户端（模拟模式）
    client = LLMClient()
    
    # 模拟表格数据
    sample_table_data = """
表格基本信息：
- 行数：5
- 列数：6
- 列名：ID, 姓名, 年龄, 城市, 薪资, 入职日期

数据类型分析：
{
  "ID": "int64",
  "姓名": "object",
  "年龄": "int64",
  "城市": "object",
  "薪资": "int64",
  "入职日期": "object"
}

样本数据（前5行）：
[
  {"ID": 1, "姓名": "张三", "年龄": 25, "城市": "北京", "薪资": 8000, "入职日期": "2020-01-15"},
  {"ID": 2, "姓名": "李四", "年龄": 30, "城市": "上海", "薪资": 12000, "入职日期": "2019-06-10"},
  {"ID": 3, "姓名": "王五", "年龄": 35, "城市": "广州", "薪资": 15000, "入职日期": "2018-03-20"},
  {"ID": 4, "姓名": "赵六", "年龄": 40, "城市": "深圳", "薪资": 18000, "入职日期": "2017-11-05"},
  {"ID": 5, "姓名": "孙七", "年龄": 45, "城市": "杭州", "薪资": 20000, "入职日期": "2016-08-30"}
]
"""
    
    print("正在分析表格数据...")
    if client.client:
        response = client.analyze_table(sample_table_data, "comprehensive")
        print(f"分析结果：\n{response.content}")
        print(f"使用模型：{response.model}")
        if response.tokens_used:
            print(f"使用Token数：{response.tokens_used}")
    else:
        print("LLM客户端未配置，请设置API密钥后重试")
    
    print("=" * 50)


if __name__ == "__main__":
    demo_llm_usage()