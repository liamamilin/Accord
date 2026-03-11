#!/bin/bash

# Accord 一键启动脚本

echo "🚀 启动 Accord 系统..."
echo ""

# 检查是否在项目根目录
if [ ! -d "api" ] || [ ! -d "web" ]; then
    echo "❌ 错误：请在项目根目录运行此脚本"
    exit 1
fi

# 清理函数
cleanup() {
    echo ""
    echo "🛑 正在停止服务..."
    
    # 杀死后端进程
    if [ -n "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null
        echo "✓ 后端服务已停止"
    fi
    
    # 杀死前端进程
    if [ -n "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null
        echo "✓ 前端服务已停止"
    fi
    
    # 杀死所有子进程
    pkill -P $$ 2>/dev/null
    
    exit 0
}

# 捕获退出信号
trap cleanup SIGINT SIGTERM

# 启动后端 API
echo "📡 启动后端 API..."
cd api
python3 main.py &
BACKEND_PID=$!
cd ..

# 等待后端启动
echo "⏳ 等待后端 API 启动..."
sleep 5

# 检查后端是否启动成功
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo "❌ 后端 API 启动失败"
    exit 1
fi

echo "✓ 后端 API 已启动 (PID: $BACKEND_PID)"
echo "  API 地址: http://localhost:8000"
echo "  API 文档: http://localhost:8000/docs"
echo ""

# 启动前端应用
echo "🎨 启动前端应用..."
cd web

# 检查 node_modules 是否存在
if [ ! -d "node_modules" ]; then
    echo "📦 首次运行，正在安装依赖..."
    npm install
fi

npm run dev &
FRONTEND_PID=$!
cd ..

# 等待前端启动
echo "⏳ 等待前端应用启动..."
sleep 5

# 检查前端是否启动成功
if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo "❌ 前端应用启动失败"
    cleanup
    exit 1
fi

echo "✓ 前端应用已启动 (PID: $FRONTEND_PID)"
echo "  访问地址: http://localhost:3000"
echo ""

echo "======================================"
echo "✅ Accord 系统已成功启动！"
echo "======================================"
echo ""
echo "📡 后端 API: http://localhost:8000"
echo "📚 API 文档: http://localhost:8000/docs"
echo "🎨 前端应用: http://localhost:3000"
echo ""
echo "按 Ctrl+C 停止所有服务"
echo "======================================"
echo ""

# 保持脚本运行
wait