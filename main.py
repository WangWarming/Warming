"""
表格解析Web应用主程序
使用FastAPI构建的表格上传和智能分析系统
"""

import os
import tempfile
import shutil
from pathlib import Path
from typing import Optional
import logging

from fastapi import FastAPI, File, UploadFile, HTTPException, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn

from table_parser import TableParser
from llm_client import LLMClient, LLMResponse

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title="智能表格解析系统",
    description="基于大模型的表格内容解析和分析工具",
    version="1.0.0"
)

# 初始化组件
table_parser = TableParser()
llm_client = LLMClient()

# 创建模板目录
templates_dir = Path("templates")
templates_dir.mkdir(exist_ok=True)

# 创建静态文件目录
static_dir = Path("static")
static_dir.mkdir(exist_ok=True)

# 设置模板和静态文件
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# 临时文件存储目录
temp_dir = Path("temp_uploads")
temp_dir.mkdir(exist_ok=True)


@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    """主页"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    analysis_type: str = Form("comprehensive")
):
    """
    上传文件并进行分析
    
    Args:
        file: 上传的文件
        analysis_type: 分析类型 (comprehensive, summary, insights)
        
    Returns:
        分析结果JSON
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="未选择文件")
    
    # 检查文件格式
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in table_parser.supported_formats:
        raise HTTPException(
            status_code=400, 
            detail=f"不支持的文件格式: {file_ext}。支持的格式: {', '.join(table_parser.supported_formats)}"
        )
    
    # 保存临时文件
    temp_file_path = temp_dir / f"upload_{file.filename}"
    try:
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # 解析表格
        logger.info(f"开始解析文件: {file.filename}")
        table_analysis = table_parser.parse_file(temp_file_path)
        
        # 格式化数据用于LLM分析
        formatted_data = table_parser.format_for_llm(table_analysis)
        
        # 调用LLM分析
        logger.info(f"开始LLM分析，类型: {analysis_type}")
        llm_response = llm_client.analyze_table(formatted_data, analysis_type)
        
        # 组合返回结果
        result = {
            "success": True,
            "filename": file.filename,
            "file_size": len(await file.read()),
            "table_analysis": table_analysis,
            "llm_analysis": {
                "content": llm_response.content,
                "model": llm_response.model,
                "tokens_used": llm_response.tokens_used,
                "timestamp": llm_response.timestamp
            },
            "analysis_type": analysis_type
        }
        
        logger.info(f"文件分析完成: {file.filename}")
        return JSONResponse(result)
        
    except Exception as e:
        logger.error(f"文件处理失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"文件处理失败: {str(e)}")
    
    finally:
        # 清理临时文件
        if temp_file_path.exists():
            temp_file_path.unlink()


@app.post("/query")
async def custom_query(
    table_data: str = Form(...),
    query: str = Form(...)
):
    """
    自定义查询表格数据
    
    Args:
        table_data: 表格数据JSON字符串
        query: 用户查询问题
        
    Returns:
        查询结果
    """
    try:
        # 调用LLM进行自定义查询
        llm_response = llm_client.custom_query(table_data, query)
        
        result = {
            "success": True,
            "query": query,
            "response": llm_response.content,
            "model": llm_response.model,
            "tokens_used": llm_response.tokens_used,
            "timestamp": llm_response.timestamp
        }
        
        return JSONResponse(result)
        
    except Exception as e:
        logger.error(f"自定义查询失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"查询失败: {str(e)}")


@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "components": {
            "table_parser": "ready",
            "llm_client": "ready" if llm_client.client else "not_configured"
        }
    }


@app.get("/api/info")
async def api_info():
    """API信息"""
    return {
        "name": "智能表格解析系统",
        "version": "1.0.0",
        "supported_formats": table_parser.supported_formats,
        "analysis_types": ["comprehensive", "summary", "insights"],
        "llm_model": llm_client.model
    }


def create_templates():
    """创建HTML模板文件"""
    
    # 主页模板
    index_html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>智能表格解析系统</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #2196F3 0%, #21CBF3 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        
        .main-content {
            padding: 40px;
        }
        
        .upload-section {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 30px;
            margin-bottom: 30px;
            border: 2px dashed #ddd;
            transition: all 0.3s ease;
        }
        
        .upload-section:hover {
            border-color: #2196F3;
            background: #f0f8ff;
        }
        
        .upload-area {
            text-align: center;
        }
        
        .file-input {
            display: none;
        }
        
        .upload-btn {
            background: #2196F3;
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
            transition: all 0.3s ease;
            margin: 10px;
        }
        
        .upload-btn:hover {
            background: #1976D2;
            transform: translateY(-2px);
        }
        
        .analysis-options {
            margin: 20px 0;
        }
        
        .radio-group {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin: 15px 0;
        }
        
        .radio-option {
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .results-section {
            display: none;
            margin-top: 30px;
        }
        
        .result-card {
            background: white;
            border-radius: 10px;
            padding: 25px;
            margin: 15px 0;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            border-left: 4px solid #2196F3;
        }
        
        .result-title {
            font-size: 1.3em;
            font-weight: bold;
            color: #333;
            margin-bottom: 15px;
        }
        
        .loading {
            text-align: center;
            padding: 40px;
        }
        
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #2196F3;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .error {
            background: #ffebee;
            color: #c62828;
            border-left-color: #f44336;
        }
        
        .success {
            background: #e8f5e8;
            color: #2e7d32;
            border-left-color: #4caf50;
        }
        
        .query-section {
            margin-top: 20px;
            padding: 20px;
            background: #f5f5f5;
            border-radius: 8px;
        }
        
        .query-input {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 6px;
            margin: 10px 0;
            font-size: 14px;
        }
        
        .btn-secondary {
            background: #6c757d;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
        }
        
        .btn-secondary:hover {
            background: #5a6268;
        }
        
        pre {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 6px;
            overflow-x: auto;
            white-space: pre-wrap;
            font-family: 'Courier New', monospace;
            font-size: 13px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 智能表格解析系统</h1>
            <p>上传表格文件，AI智能分析数据洞察</p>
        </div>
        
        <div class="main-content">
            <div class="upload-section">
                <div class="upload-area">
                    <h3>📊 选择表格文件</h3>
                    <p>支持格式：CSV, Excel (.xlsx, .xls), JSON, TSV</p>
                    
                    <form id="uploadForm" enctype="multipart/form-data">
                        <input type="file" id="fileInput" class="file-input" accept=".csv,.xlsx,.xls,.json,.tsv">
                        <button type="button" onclick="document.getElementById('fileInput').click()" class="upload-btn">
                            📁 选择文件
                        </button>
                        <div id="fileName" style="margin: 10px 0; font-weight: bold;"></div>
                        
                        <div class="analysis-options">
                            <h4>分析类型：</h4>
                            <div class="radio-group">
                                <label class="radio-option">
                                    <input type="radio" name="analysis_type" value="comprehensive" checked>
                                    <span>📈 综合分析</span>
                                </label>
                                <label class="radio-option">
                                    <input type="radio" name="analysis_type" value="summary">
                                    <span>📋 快速摘要</span>
                                </label>
                                <label class="radio-option">
                                    <input type="radio" name="analysis_type" value="insights">
                                    <span>💡 业务洞察</span>
                                </label>
                            </div>
                        </div>
                        
                        <button type="submit" class="upload-btn" style="background: #4CAF50;">
                            🔍 开始分析
                        </button>
                    </form>
                </div>
            </div>
            
            <div id="results" class="results-section">
                <!-- 结果将在这里显示 -->
            </div>
        </div>
    </div>

    <script>
        // 文件选择处理
        document.getElementById('fileInput').addEventListener('change', function(e) {
            const fileName = e.target.files[0]?.name || '';
            document.getElementById('fileName').textContent = fileName ? `已选择: ${fileName}` : '';
        });

        // 表单提交处理
        document.getElementById('uploadForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const fileInput = document.getElementById('fileInput');
            const file = fileInput.files[0];
            
            if (!file) {
                alert('请先选择文件！');
                return;
            }
            
            const analysisType = document.querySelector('input[name="analysis_type"]:checked').value;
            
            // 显示加载状态
            const results = document.getElementById('results');
            results.style.display = 'block';
            results.innerHTML = `
                <div class="loading">
                    <div class="spinner"></div>
                    <p>正在分析表格数据，请稍候...</p>
                </div>
            `;
            
            // 创建FormData
            const formData = new FormData();
            formData.append('file', file);
            formData.append('analysis_type', analysisType);
            
            try {
                const response = await fetch('/upload', {
                    method: 'POST',
                    body: formData
                });
                
                const result = await response.json();
                
                if (result.success) {
                    displayResults(result);
                } else {
                    throw new Error(result.detail || '分析失败');
                }
                
            } catch (error) {
                results.innerHTML = `
                    <div class="result-card error">
                        <div class="result-title">❌ 分析失败</div>
                        <p>${error.message}</p>
                    </div>
                `;
            }
        });

        function displayResults(result) {
            const results = document.getElementById('results');
            
            results.innerHTML = `
                <div class="result-card success">
                    <div class="result-title">✅ 分析完成</div>
                    <p><strong>文件名:</strong> ${result.filename}</p>
                    <p><strong>分析类型:</strong> ${result.analysis_type}</p>
                    <p><strong>使用模型:</strong> ${result.llm_analysis.model}</p>
                    ${result.llm_analysis.tokens_used ? `<p><strong>Token使用量:</strong> ${result.llm_analysis.tokens_used}</p>` : ''}
                </div>
                
                <div class="result-card">
                    <div class="result-title">🤖 AI分析结果</div>
                    <pre>${result.llm_analysis.content}</pre>
                </div>
                
                <div class="result-card">
                    <div class="result-title">📊 表格基础信息</div>
                    <p><strong>行数:</strong> ${result.table_analysis.basic_info.rows}</p>
                    <p><strong>列数:</strong> ${result.table_analysis.basic_info.columns}</p>
                    <p><strong>列名:</strong> ${result.table_analysis.basic_info.column_names.join(', ')}</p>
                </div>
                
                <div class="query-section">
                    <h4>💬 自定义提问</h4>
                    <p>对这个表格有其他问题？输入您的问题：</p>
                    <input type="text" id="customQuery" class="query-input" placeholder="例如：这个表格中年龄最大的人是谁？">
                    <button onclick="submitQuery()" class="btn-secondary">提问</button>
                    <div id="queryResult" style="margin-top: 15px;"></div>
                </div>
            `;
            
            // 保存表格数据供自定义查询使用
            window.currentTableData = JSON.stringify(result.table_analysis, null, 2);
        }

        async function submitQuery() {
            const query = document.getElementById('customQuery').value.trim();
            if (!query) {
                alert('请输入问题！');
                return;
            }
            
            const queryResult = document.getElementById('queryResult');
            queryResult.innerHTML = '<p>🤔 AI正在思考...</p>';
            
            try {
                const formData = new FormData();
                formData.append('table_data', window.currentTableData);
                formData.append('query', query);
                
                const response = await fetch('/query', {
                    method: 'POST',
                    body: formData
                });
                
                const result = await response.json();
                
                if (result.success) {
                    queryResult.innerHTML = `
                        <div style="background: #f0f8ff; padding: 15px; border-radius: 6px; border-left: 4px solid #2196F3;">
                            <strong>问题:</strong> ${result.query}<br><br>
                            <strong>回答:</strong><br>
                            <pre style="margin-top: 10px;">${result.response}</pre>
                        </div>
                    `;
                } else {
                    throw new Error(result.detail || '查询失败');
                }
                
            } catch (error) {
                queryResult.innerHTML = `<p style="color: red;">❌ 查询失败: ${error.message}</p>`;
            }
            
            // 清空输入框
            document.getElementById('customQuery').value = '';
        }
    </script>
</body>
</html>'''
    
    # 保存模板文件
    with open(templates_dir / "index.html", "w", encoding="utf-8") as f:
        f.write(index_html)
    
    logger.info("HTML模板创建完成")


def main():
    """主函数"""
    # 创建必要的目录和文件
    create_templates()
    
    # 检查环境配置
    if not os.getenv('OPENAI_API_KEY'):
        logger.warning("⚠️  未设置OPENAI_API_KEY环境变量，LLM功能将不可用")
        logger.info("请设置环境变量或创建.env文件配置API密钥")
    
    # 启动服务器
    logger.info("🚀 启动智能表格解析系统...")
    logger.info("📊 访问地址: http://localhost:8000")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


if __name__ == "__main__":
    main()