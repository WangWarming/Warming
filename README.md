# 🚀 智能表格解析系统

基于大模型的智能表格内容解析和分析工具，支持多种格式的表格文件上传，自动识别数据结构，并通过AI模型提供深度分析洞察。

## 📋 功能特性

### 🔧 核心功能
- **多格式支持**：支持 CSV、Excel (.xlsx/.xls)、JSON、TSV 等主流表格格式
- **智能解析**：自动识别表格结构、数据类型、缺失值等基础信息
- **AI分析**：集成大模型API，提供三种分析模式：
  - 📈 **综合分析**：全面的数据结构和洞察分析
  - 📋 **快速摘要**：简洁的数据概要和关键发现
  - 💡 **业务洞察**：专注于业务价值的深度分析
- **自定义查询**：支持用户针对表格数据提出自定义问题
- **友好界面**：现代化的Web界面，支持拖拽上传和实时结果展示

### 🎯 技术特点
- **高性能**：基于FastAPI构建，支持异步处理
- **易扩展**：模块化设计，支持多种LLM提供商
- **数据安全**：本地处理，文件自动清理
- **错误处理**：完善的异常处理和用户友好的错误提示

## 🏗️ 项目架构

```
智能表格解析系统/
├── main.py              # FastAPI主应用
├── table_parser.py      # 表格解析核心模块
├── llm_client.py        # 大模型客户端
├── demo_data.py         # 完整演示数据生成器
├── simple_demo.py       # 简化演示数据生成器
├── start.sh             # 启动脚本
├── requirements.txt     # Python依赖
├── .env.example         # 环境变量示例
├── README.md           # 项目文档
├── templates/          # HTML模板
│   └── index.html      # 主页面模板
├── static/             # 静态文件目录
├── demo_files/         # 演示数据文件
└── temp_uploads/       # 临时文件存储
```

## 🚀 快速开始

### 1. 环境要求
- Python 3.8+
- 网络连接（用于LLM API调用）

### 2. 安装依赖

```bash
# 克隆项目
git clone <项目地址>
cd intelligent-table-parser

# 创建虚拟环境（推荐）
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置API密钥

创建 `.env` 文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，添加您的API密钥：

```env
# OpenAI API 配置
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1

# 或使用其他LLM提供商
# ANTHROPIC_API_KEY=your_anthropic_key_here
```

### 4. 启动应用

```bash
# 使用启动脚本（推荐）
./start.sh

# 或直接运行
python3 main.py
```

### 5. 访问应用

打开浏览器访问：http://localhost:8000

## 📊 使用指南

### 上传和分析表格

1. **选择文件**：点击"选择文件"按钮，上传支持格式的表格文件
2. **选择分析类型**：
   - 综合分析：完整的数据分析报告
   - 快速摘要：简洁的数据概要
   - 业务洞察：专注业务价值的分析
3. **开始分析**：点击"开始分析"按钮
4. **查看结果**：系统将显示AI分析结果和表格基础信息

### 自定义查询

分析完成后，您可以：
- 在"自定义提问"区域输入具体问题
- 例如："这个表格中薪资最高的员工是谁？"
- 点击"提问"获取AI回答

### 演示数据

项目包含多个演示文件（位于 `demo_files/` 目录）：
- 👥 **员工数据.csv**：包含员工基本信息和薪资数据
- 💰 **销售数据.csv**：产品销售记录和业绩数据
- 📊 **财务数据.csv**：月度财务指标和趋势分析
- 👤 **用户数据.json**：用户活跃度和消费数据
- 📦 **产品库存.tsv**：产品库存和供应商信息

## 🔧 API 接口

### 文件上传分析
```http
POST /upload
Content-Type: multipart/form-data

参数:
- file: 表格文件
- analysis_type: 分析类型 (comprehensive/summary/insights)
```

### 自定义查询
```http
POST /query
Content-Type: application/x-www-form-urlencoded

参数:
- table_data: 表格数据JSON字符串
- query: 查询问题
```

### 健康检查
```http
GET /health
```

### API信息
```http
GET /api/info
```

## 🛠️ 开发指南

### 核心模块说明

#### 1. TableParser (table_parser.py)
```python
from table_parser import TableParser

parser = TableParser()
result = parser.parse_file('data.csv')
formatted_text = parser.format_for_llm(result)
```

#### 2. LLMClient (llm_client.py)
```python
from llm_client import LLMClient

client = LLMClient(api_key='your-key')
response = client.analyze_table(formatted_data, 'comprehensive')
```

### 扩展新的文件格式

在 `TableParser` 类中添加新格式支持：

```python
def parse_file(self, file_path):
    # 添加新格式检测
    if file_ext == '.new_format':
        df = self._parse_new_format(file_path)
    # ...
```

### 集成新的LLM提供商

在 `LLMClient` 类中添加新的API客户端：

```python
def _call_new_llm_provider(self, messages):
    # 实现新提供商的API调用
    pass
```

## 🔍 故障排除

### 常见问题

1. **依赖安装失败**
   ```bash
   # 升级pip
   python3 -m pip install --upgrade pip
   
   # 使用清华源
   pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/
   ```

2. **虚拟环境创建失败**
   ```bash
   # 安装venv模块
   sudo apt install python3-venv  # Ubuntu/Debian
   ```

3. **LLM API调用失败**
   - 检查网络连接
   - 验证API密钥是否正确
   - 确认API额度是否充足

4. **文件解析错误**
   - 检查文件格式是否支持
   - 确认文件内容完整性
   - 尝试不同的编码格式

### 日志查看

应用启动时会在控制台输出详细日志：
```bash
# 查看详细日志
python3 main.py
```

## 📈 性能优化

### 建议配置

- **内存要求**：建议至少2GB可用内存
- **文件大小**：单个文件建议不超过100MB
- **并发处理**：支持多用户同时使用

### 生产环境部署

```bash
# 使用Gunicorn部署
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker

# 使用Docker部署
docker build -t table-parser .
docker run -p 8000:8000 table-parser
```

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork 项目
2. 创建特性分支: `git checkout -b feature/new-feature`
3. 提交更改: `git commit -am 'Add new feature'`
4. 推送分支: `git push origin feature/new-feature`
5. 提交Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代高性能Web框架
- [Pandas](https://pandas.pydata.org/) - 强大的数据分析库
- [OpenAI](https://openai.com/) - AI模型API服务

## 📞 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue: [项目Issue页面]
- 邮箱: [your-email@example.com]

---

## 📝 项目总结与反思

### 🎯 项目目标达成情况

✅ **已完成的功能**：
1. ✅ 多格式表格文件解析（CSV、Excel、JSON、TSV）
2. ✅ 智能数据分析和结构识别
3. ✅ 大模型API集成和调用
4. ✅ 现代化Web用户界面
5. ✅ 自定义查询功能
6. ✅ 完整的错误处理和日志系统
7. ✅ 演示数据和测试用例
8. ✅ 详细的部署和使用文档

### 🏗️ 技术架构亮点

1. **模块化设计**：核心功能分离，便于维护和扩展
2. **异步处理**：基于FastAPI的高性能Web框架
3. **错误处理**：完善的异常捕获和用户友好的错误提示
4. **数据安全**：临时文件自动清理，保护用户隐私
5. **响应式UI**：现代化的用户界面设计

### 🔧 核心代码实现

#### 表格解析器
- 支持多种文件格式的统一解析接口
- 智能数据类型识别和缺失值分析
- 自动生成适合LLM处理的格式化文本

#### LLM集成
- 多种分析模式（综合、摘要、洞察）
- 支持自定义查询和交互式问答
- 完善的API调用错误处理

#### Web界面
- 拖拽式文件上传体验
- 实时分析进度显示
- 结构化的结果展示

### 💡 创新特性

1. **多维度分析**：提供不同角度的数据分析视角
2. **交互式查询**：用户可以对分析结果进行深度提问
3. **智能洞察**：自动识别数据中的关键模式和异常
4. **业务价值导向**：专门的业务洞察分析模式

### 🎯 应用场景

1. **数据分析师**：快速理解新数据集的结构和特征
2. **业务人员**：获取数据的业务洞察和决策支持
3. **开发人员**：快速验证数据质量和格式
4. **研究人员**：探索性数据分析的起点

### 🚀 未来扩展方向

1. **更多文件格式**：支持Parquet、XML等格式
2. **可视化功能**：自动生成图表和可视化报告
3. **批量处理**：支持多文件同时处理
4. **数据清洗**：集成数据预处理和清洗功能
5. **报告导出**：支持PDF、Word等格式的分析报告导出

### 📊 项目价值

本项目成功实现了以下价值：

1. **降低门槛**：让非技术人员也能快速获得数据洞察
2. **提高效率**：自动化的数据分析大幅减少人工工作量
3. **智能化**：利用AI模型提供深度的数据理解
4. **易用性**：直观的Web界面和清晰的操作流程
5. **可扩展性**：模块化架构支持功能持续扩展

### 🔄 开发过程反思

1. **技术选型**：FastAPI + Pandas + OpenAI的组合证明是明智的选择
2. **用户体验**：重视UI/UX设计，提供友好的用户交互
3. **错误处理**：完善的异常处理确保系统稳定性
4. **文档完整性**：详细的README和代码注释便于后续维护

这个项目展示了如何将传统的数据处理技术与现代AI技术相结合，创造出真正有价值的智能化工具。通过模块化的设计和清晰的架构，系统既满足了当前需求，又为未来的扩展留下了充分的空间。