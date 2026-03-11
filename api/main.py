from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

import sys
import os

# 添加 src 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

# 导入路由
from routes import transactions, budgets, query, stats


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时初始化
    print("🚀 Accord API Server Starting...")
    yield
    # 关闭时清理
    print("🛑 Accord API Server Shutting Down...")


app = FastAPI(
    title="Accord API",
    description="个人财务管理 API",
    version="1.0.0",
    lifespan=lifespan
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(transactions.router, prefix="/api/transactions", tags=["交易"])
app.include_router(budgets.router, prefix="/api/budgets", tags=["预算"])
app.include_router(query.router, prefix="/api/query", tags=["查询"])
app.include_router(stats.router, prefix="/api/stats", tags=["统计"])


@app.get("/")
async def root():
    return {
        "message": "Welcome to Accord API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)