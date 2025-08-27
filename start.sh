#!/bin/bash

# 智能表格解析系统启动脚本

echo "🚀 智能表格解析系统启动脚本"
echo "================================"

# 检查Python版本
echo "📍 检查Python环境..."
python3 --version

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv 2>/dev/null || echo "⚠️  虚拟环境创建失败，将尝试直接运行"
fi

# 尝试激活虚拟环境
if [ -f "venv/bin/activate" ]; then
    echo "🔄 激活虚拟环境..."
    source venv/bin/activate
    
    # 安装依赖
    echo "📥 安装依赖包..."
    pip install -r requirements.txt
else
    echo "⚠️  使用系统Python环境"
    echo "💡 建议手动安装依赖: pip install fastapi uvicorn pandas python-multipart jinja2 aiofiles openai"
fi

# 检查环境变量
echo "🔑 检查环境配置..."
if [ -f ".env" ]; then
    echo "✅ 发现.env配置文件"
    source .env
elif [ -z "$OPENAI_API_KEY" ]; then
    echo "⚠️  未设置OPENAI_API_KEY环境变量"
    echo "💡 请创建.env文件或设置环境变量以启用LLM功能"
    echo "   示例: export OPENAI_API_KEY='your-api-key-here'"
fi

# 创建演示数据
echo "📊 创建演示数据..."
python3 simple_demo.py

# 启动应用
echo "🌐 启动Web应用..."
echo "📱 访问地址: http://localhost:8000"
echo "📁 演示文件位于: demo_files/ 目录"
echo "================================"

# 尝试启动FastAPI应用
python3 main.py