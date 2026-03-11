# Accord API

Accord 项目的 FastAPI 后端服务，提供 RESTful API 接口。

## 功能特性

- ✅ 交易管理（添加、查询、删除）
- ✅ 预算管理（设置、更新、删除、状态查询）
- ✅ 自然语言查询（基于 LLM）
- ✅ 数据统计（概览、趋势、分类统计）
- ✅ 完整的 API 文档（Swagger UI）

## 安装

### 1. 安装依赖

```bash
cd api
pip install -r requirements.txt
```

### 2. 确保数据库存在

确保项目根目录下的 `data/accord.db` 文件存在。如果不存在，运行：

```bash
cd ..
python -c "from src.db import init_db; init_db()"
```

### 3. 启动 Ollama 服务

```bash
ollama serve
```

## 运行

### 开发模式

```bash
cd api
python main.py
```

或使用 uvicorn：

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 生产模式

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API 文档

启动服务后，访问以下地址查看 API 文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 端点

### 交易管理

- `GET /api/transactions` - 获取交易列表
- `POST /api/transactions` - 添加交易
- `POST /api/transactions/batch` - 批量添加交易
- `DELETE /api/transactions/{id}` - 删除交易

### 预算管理

- `GET /api/budgets` - 获取预算列表
- `GET /api/budgets/status` - 获取预算状态
- `GET /api/budgets/{category}/{period}` - 获取指定预算
- `POST /api/budgets` - 设置预算
- `PUT /api/budgets/{category}/{period}` - 更新预算
- `DELETE /api/budgets/{category}/{period}` - 删除预算

### 查询

- `POST /api/query` - 自然语言查询

### 统计

- `GET /api/stats/summary` - 获取概览统计
- `GET /api/stats/by-category` - 按类别统计
- `GET /api/stats/trends` - 获取趋势数据

## 使用示例

### 添加交易

```bash
curl -X POST "http://localhost:8000/api/transactions" \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2026-03-04",
    "amount": 30.0,
    "category": "food",
    "type": "expense",
    "note": "午餐"
  }'
```

### 获取预算状态

```bash
curl -X GET "http://localhost:8000/api/budgets/status?period=monthly"
```

### 自然语言查询

```bash
curl -X POST "http://localhost:8000/api/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "这个月我花了多少钱？"
  }'
```

## 数据模型

### Transaction

```typescript
{
  date: string;        // YYYY-MM-DD
  amount: number;      // 金额
  category: string;    // 类别
  type: "expense" | "income";
  account?: string;    // 账户（可选）
  note?: string;       // 备注（可选）
}
```

### Budget

```typescript
{
  category: string;    // 类别
  amount: number;      // 预算金额
  period: "monthly" | "yearly";
}
```

### BudgetStatus

```typescript
{
  category: string;
  budget_amount: number;
  used_amount: number;
  remaining_amount: number;
  percentage: number;
  period: string;
}
```

## 技术栈

- FastAPI - Web 框架
- Pydantic - 数据验证
- SQLite - 数据库
- Ollama - LLM 服务

## 注意事项

1. 确保 Ollama 服务已启动并运行
2. 确保 LLM 模型已下载（如 llama3.2）
3. API 服务默认运行在 8000 端口
4. CORS 已配置，允许来自 localhost:3000 的请求