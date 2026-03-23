# Accord - 个人财务管理系统

## 项目概述

**Accord** 是一个全栈个人财务管理系统，支持三种交互方式：CLI 命令行、Web 界面和 RESTful API。系统允许用户记录交易并使用自然语言查询财务数据，支持中英文双语输入，默认使用 LLM（Ollama）进行智能解析，并将结构化数据存储在本地 SQLite 数据库中。

### 核心特性

#### 交互方式
- **CLI 命令行**：完整的命令行工具，支持所有核心功能
- **Web 界面**：现代化的 Web 界面，提供直观的数据可视化
- **RESTful API**：完整的 API 接口，支持第三方集成

#### 数据管理
- **双语支持**：完整的中文和英文自然语言支持
- **本地优先**：所有数据存储在本地 SQLite 数据库中（`./data/accord.db`）
- **自然语言交互**：支持自然语言输入和查询
- **LLM 智能解析**：默认使用 Ollama 本地大模型进行智能解析

#### 功能特性
- **交易管理**：添加、查询、删除交易记录，支持批量操作
- **预算管理**：设置、更新、删除预算，实时监控预算使用情况
- **记录管理**：支持按日期、类别、类型筛选交易记录
- **数据统计**：概览统计、类别统计、趋势分析
- **自然语言查询**：使用自然语言查询财务数据
- **进度可视化**：预算使用进度条、类别统计图表

#### 技术特性
- **模块化架构**：三层架构（CLI、API、Web），清晰分离，易于维护和扩展
- **一键启动**：提供 `start.sh` 脚本，快速启动整个系统
- **API 文档**：自动生成 Swagger UI 文档
- **类型安全**：前端使用 TypeScript，后端使用 Pydantic 验证
- **响应式设计**：Web 界面支持桌面和移动设备

### 技术栈

#### CLI 层
- **语言**：Python >= 3.10
- **数据库**：SQLite（Python 内置）
- **CLI 框架**：Click >= 8.0.0
- **HTTP 请求**：Requests >= 2.31.0
- **AI/解析**：LLM（Ollama，必需）

#### API 层
- **框架**：FastAPI >= 0.109.0
- **服务器**：Uvicorn >= 0.27.0
- **数据验证**：Pydantic >= 2.5.3
- **CORS**：CORS >= 1.0.1
- **文件上传**：python-multipart >= 0.0.6

#### Web 层
- **框架**：Next.js 14.1.0
- **UI 库**：React 18
- **类型安全**：TypeScript 5
- **样式**：Tailwind CSS 3.3.0
- **图表**：Recharts 2.10.4
- **状态管理**：Zustand 4.5.0
- **HTTP 客户端**：Axios 1.6.7
- **日期处理**：date-fns 3.3.1

## 项目结构

当前项目采用三层架构，包含以下文件和目录：

```
Accord/
├── src/                          # 核心业务逻辑
│   ├── __init__.py
│   ├── cli.py                    # CLI 命令入口（使用 Click）
│   ├── db.py                     # SQLite 数据库操作
│   ├── llm_parser.py             # LLM 解析器（Ollama 集成）
│   └── query.py                  # 查询系统（支持中文输出）
├── api/                          # FastAPI 后端服务
│   ├── main.py                   # API 应用入口
│   ├── models.py                 # Pydantic 数据模型
│   ├── routes/                   # API 路由
│   │   ├── __init__.py
│   │   ├── transactions.py       # 交易管理接口
│   │   ├── budgets.py            # 预算管理接口
│   │   ├── query.py              # 自然语言查询接口
│   │   └── stats.py              # 统计数据接口
│   ├── requirements.txt          # API 依赖
│   └── README.md                 # API 文档
├── web/                          # Next.js 前端应用
│   ├── app/                      # Next.js App Router
│   │   ├── page.tsx              # 首页（仪表盘）
│   │   ├── layout.tsx            # 应用布局
│   │   ├── globals.css           # 全局样式
│   │   └── budgets/              # 预算管理页面
│   │       └── page.tsx
│   ├── components/               # React 组件
│   │   ├── BudgetCard.tsx        # 预算卡片组件
│   │   ├── BudgetDialog.tsx      # 预算对话框组件
│   │   ├── TransactionDialog.tsx # 交易对话框组件
│   │   └── DateRangePicker.tsx   # 日期范围选择组件
│   ├── types/                    # TypeScript 类型定义
│   │   └── index.ts
│   ├── lib/                      # 工具函数和 API 客户端
│   ├── package.json              # 前端依赖
│   ├── next.config.js            # Next.js 配置
│   ├── tailwind.config.ts        # Tailwind CSS 配置
│   ├── tsconfig.json             # TypeScript 配置
│   └── README.md                 # Web 文档
├── data/                         # 数据目录
│   └── accord.db                 # SQLite 数据库文件
├── spec/                         # 项目规格
│   └── Accord_spec.yaml          # 项目规格说明
├── main.py                       # Python 入口点
├── accord                        # CLI 可执行脚本
├── start.sh                      # 一键启动脚本
├── requirements.txt              # CLI 核心依赖
├── test_budget.py                # 预算功能测试脚本
├── USER_GUIDE.md                 # 用户使用指南
├── AGENTS.md                     # AI Agent 文档（本文件）
└── .gitignore                    # Git 忽略配置
```

## 数据模型

### 数据库位置
```
./data/accord.db
```

### 数据库表结构

**transactions（交易表）**
- `id`: integer primary key autoincrement - 主键
- `date`: text not null - 交易日期（YYYY-MM-DD 格式）
- `amount`: real not null - 金额
- `category`: text not null - 类别（food, transport, entertainment, shopping, utilities, health, education, salary, other）
- `account`: text - 账户（可选）
- `type`: text not null - 类型（expense/income）
- `note`: text - 备注（可选）

**budgets（预算表）**
- `id`: integer primary key autoincrement - 主键
- `category`: text not null - 类别
- `amount`: real not null - 预算金额
- `period`: text not null - 周期（monthly/yearly）

### 支持的交易类别

| 类别代码 | 中文关键词 | 英文关键词 |
|---------|-----------|-----------|
| food | 食物、午餐、晚餐、早餐、餐厅、咖啡、零食、买菜、超市 | food, lunch, dinner, breakfast, restaurant, cafe, snack, grocery |
| transport | 交通、出租车、公交、地铁、火车、汽油、停车、打车 | transport, taxi, bus, train, metro, gas, parking |
| entertainment | 娱乐、电影、游戏、演出、订阅 | entertainment, movie, game, concert, show |
| shopping | 购物、衣服、鞋子、商店、网购 | shopping, clothes, shoes, store, amazon |
| utilities | 水电、电费、水费、网络、话费、账单 | utility, electric, water, internet, phone |
| health | 医疗、药、医生、医院、药店 | medicine, doctor, health, pharmacy |
| education | 教育、书、课程、学费、学校 | education, book, course, school |
| salary | 工资、薪水、薪资 | salary, wage, paycheck |
| other | 其他、杂项 | misc, other |

## 开发阶段

项目已完成所有 9 个主要阶段，从 CLI 工具演进为全栈应用：

### ✅ Phase 1: 搭建脚手架（Scaffold）
- ✅ 创建项目结构（src 布局）
- ✅ 设置 SQLite 数据库连接（`./data/accord.db`）
- ✅ 创建 transactions 和 budgets 表

### ✅ Phase 2: 交易引擎（Transaction Engine）
- ✅ 实现交易插入功能
- ✅ 创建基本 CLI 命令：`accord add --amount 30 --category food --type expense`

### ✅ Phase 3: LLM 解析器（LLM Parsing）
- ✅ 实现 LLM 解析器（Ollama 集成）
  - 示例："I spent 30 on lunch" → amount=30, category=food, type=expense
  - 示例："我花了30元买午餐" → amount=30, category=food, type=expense
- ✅ 创建 NL 输入命令：`accord nl "I spent 30 on lunch"`
- ✅ 创建批量 NL 输入命令：`accord nl-batch 我今天午餐 15 , 电费 50 , 晚上买菜 15`

### ✅ Phase 4: 查询系统（Query System）
- ✅ 实现基本查询功能（今日支出、本月总支出、本年总支出、类别支出）
- ✅ 实现 LLM 查询解析（中英文）
- ✅ 创建查询命令：`accord ask "How much did I spend this month?"`

### ✅ Phase 5: 预算系统（Budget System）
- ✅ 实现预算表的插入、更新、删除和查询
- ✅ 创建预算管理命令：
  - `budget set <类别> <金额> <周期>` - 设置新预算
  - `budget update <类别> <金额> <周期>` - 更新现有预算
  - `budget delete <类别> <周期>` - 删除预算
  - `budget list` - 列出所有预算
- ✅ 实现预算对比查询和超支检查

### ✅ Phase 6: 响应层（Response Layer）
- ✅ 实现 LLM 响应格式化
- ✅ 完成端到端流程：NL 输入 → LLM 解析 → 存储 → 查询 → NL 输出

### ✅ Phase 7: 记录管理（Transaction Management）
- ✅ 实现交易记录列举功能（支持按日期、类别、类型筛选）
- ✅ 实现交易记录删除功能（支持批量删除）
- ✅ 创建管理命令：
  - `list --date <日期>` - 列举指定日期的记录
  - `list --category <类别>` - 列举指定类别的记录
  - `list --type <类型>` - 列举指定类型的记录
  - `delete <ID1> <ID2> ...` - 删除指定 ID 的记录（支持批量）

### ✅ Phase 8: API 服务层（API Service Layer）
- ✅ 实现 FastAPI 后端服务
- ✅ 创建 RESTful API 接口：
  - 交易管理接口（增删查）
  - 预算管理接口（增删改查）
  - 自然语言查询接口
  - 统计数据接口（概览、类别、趋势）
- ✅ 实现 Swagger UI 自动文档
- ✅ 配置 CORS 支持前端调用

### ✅ Phase 9: Web 界面（Web Interface）
- ✅ 实现 Next.js 前端应用
- ✅ 创建仪表盘页面（概览统计、预算状态、分类统计）
- ✅ 创建预算管理页面
- ✅ 实现交易添加对话框
- ✅ 实现预算管理对话框
- ✅ 集成 Tailwind CSS 样式
- ✅ 配置 API 代理和调用
- ✅ 实现自定义日期范围选择功能
  * 支持预设范围（今天、本周、本月、今年、全部）
  * 支持自定义日期范围（开始日期和结束日期）
  * 支持按月选择（选择特定月份）
  * 更新 API 接口支持日期范围参数
  * 集成日期选择器到仪表盘页面

## 开发规范

### 执行规则
1. 在开始之前阅读所有规范文件
2. 严格遵循数据模型
3. 不要硬编码值
4. 保持函数小而可测试
5. 使用清晰的模块分离
6. 不要覆盖不相关的文件
7. 优先使用简单实现而非复杂实现
8. 所有数据存储在项目目录下，确保可移植性

### 验证规则
- 每个任务完成后通过 CLI 命令验证
- 如果验证失败，不要继续

## CLI 命令参考

### 添加交易

#### 方式一：使用参数
```bash
accord add --amount 30 --category food --type expense
accord add --amount 5000 --category salary --type income
accord add --amount 200 --category shopping --type expense --date 2026-03-01 --note "买衣服"
```

#### 方式二：使用自然语言（推荐）
```bash
# 英文
accord nl "I spent 30 on lunch"
accord nl "I earned 5000 salary"

# 中文
accord nl "我花了30元买午餐"
accord nl "我赚了5000元工资"
```

#### 方式三：批量添加（无需引号）
```bash
# 使用逗号分隔多条交易
accord nl-batch 我今天午餐 15 , 电费 50 , 晚上买菜 15

# 英文批量输入
accord nl-batch I spent 30 on lunch, Paid 50 for utilities, Evening snack 20
```

### 查询功能

```bash
# 英文
accord ask "How much did I spend today?"
accord ask "How much did I spend this month?"
accord ask "How much did I spend on food?"
accord ask "Did I exceed my food budget?"
accord ask "What's my budget status?"

# 中文
accord ask "今天我花了多少钱？"
accord ask "我这个月花了多少钱？"
accord ask "食物花了多少钱？"
accord ask "食物预算超出了吗？"
accord ask "预算状态如何？"
```

### 交易记录管理

#### 列举记录
```bash
# 列举今天的记录
accord list

# 列举指定日期的记录
accord list --date 2026-03-01

# 列举指定类别的记录
accord list --category food

# 列举支出记录
accord list --type expense

# 组合筛选
accord list --date 2026-03-01 --category food --type expense
```

#### 删除记录
```bash
# 删除单条记录
accord delete 4

# 批量删除（多个 ID 用空格分隔）
accord delete 4 5 6 7
```

### 预算管理

```bash
# 设置预算
accord budget set food 500 monthly
accord budget set transport 300 monthly

# 更新预算
accord budget update food 600 monthly

# 删除预算
accord budget delete food monthly

# 列出所有预算
accord budget list

# 查看预算状态（通过 ask 命令）
accord ask "What's my budget status?"
accord ask "食物预算超出了吗？"
```

### 帮助命令

```bash
accord --help              # 查看所有命令
accord add --help          # 查看 add 命令帮助
accord nl --help           # 查看 nl 命令帮助
accord list --help         # 查看 list 命令帮助
accord delete --help       # 查看 delete 命令帮助
accord budget --help       # 查看 budget 命令帮助
```

## API 接口参考

### 基础信息

- **API 基础 URL**：http://localhost:8000
- **API 文档**：http://localhost:8000/docs
- **ReDoc 文档**：http://localhost:8000/redoc
- **健康检查**：http://localhost:8000/health

### 交易管理接口

#### 获取交易列表
```bash
GET /api/transactions
```

查询参数：
- `date`（可选）：筛选日期（YYYY-MM-DD）
- `category`（可选）：筛选类别
- `type`（可选）：筛选类型（expense/income）
- `limit`（可选）：限制返回数量
- `offset`（可选）：偏移量

示例：
```bash
curl "http://localhost:8000/api/transactions?category=food&type=expense&limit=10"
```

#### 添加交易
```bash
POST /api/transactions
Content-Type: application/json
```

请求体：
```json
{
  "date": "2026-03-20",
  "amount": 30.0,
  "category": "food",
  "type": "expense",
  "account": "现金",
  "note": "午餐"
}
```

示例：
```bash
curl -X POST "http://localhost:8000/api/transactions" \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2026-03-20",
    "amount": 30.0,
    "category": "food",
    "type": "expense",
    "note": "午餐"
  }'
```

#### 批量添加交易
```bash
POST /api/transactions/batch
Content-Type: application/json
```

请求体：
```json
{
  "transactions": [
    {
      "date": "2026-03-20",
      "amount": 15.0,
      "category": "food",
      "type": "expense",
      "note": "早餐"
    },
    {
      "date": "2026-03-20",
      "amount": 50.0,
      "category": "utilities",
      "type": "expense",
      "note": "电费"
    }
  ]
}
```

#### 删除交易
```bash
DELETE /api/transactions/{id}
```

示例：
```bash
curl -X DELETE "http://localhost:8000/api/transactions/1"
```

### 预算管理接口

#### 获取预算列表
```bash
GET /api/budgets
```

查询参数：
- `period`（可选）：筛选周期（monthly/yearly）

示例：
```bash
curl "http://localhost:8000/api/budgets?period=monthly"
```

#### 获取预算状态
```bash
GET /api/budgets/status?period=monthly
```

返回每个类别的预算使用情况：
```json
[
  {
    "category": "food",
    "budget_amount": 500.0,
    "used_amount": 300.0,
    "remaining_amount": 200.0,
    "percentage": 60.0,
    "period": "monthly"
  }
]
```

#### 获取指定预算
```bash
GET /api/budgets/{category}/{period}
```

示例：
```bash
curl "http://localhost:8000/api/budgets/food/monthly"
```

#### 设置预算
```bash
POST /api/budgets
Content-Type: application/json
```

请求体：
```json
{
  "category": "food",
  "amount": 500.0,
  "period": "monthly"
}
```

示例：
```bash
curl -X POST "http://localhost:8000/api/budgets" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "food",
    "amount": 500.0,
    "period": "monthly"
  }'
```

#### 更新预算
```bash
PUT /api/budgets/{category}/{period}
Content-Type: application/json
```

请求体：
```json
{
  "amount": 600.0
}
```

示例：
```bash
curl -X PUT "http://localhost:8000/api/budgets/food/monthly" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 600.0
  }'
```

#### 删除预算
```bash
DELETE /api/budgets/{category}/{period}
```

示例：
```bash
curl -X DELETE "http://localhost:8000/api/budgets/food/monthly"
```

### 查询接口

#### 自然语言查询
```bash
POST /api/query
Content-Type: application/json
```

请求体：
```json
{
  "question": "这个月我花了多少钱？"
}
```

示例：
```bash
curl -X POST "http://localhost:8000/api/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "这个月我花了多少钱？"
  }'
```

### 统计接口

#### 获取概览统计
```bash
GET /api/stats/summary
```

查询参数：
- `period`：时间周期（today/week/month/year/all）
- `start_date`：自定义开始日期（YYYY-MM-DD）
- `end_date`：自定义结束日期（YYYY-MM-DD）

返回：
```json
{
  "total_expense": 1000.0,
  "total_income": 5000.0,
  "net_income": 4000.0,
  "transaction_count": 25
}
```

示例：
```bash
# 使用预设周期
curl "http://localhost:8000/api/stats/summary?period=month"

# 使用自定义日期范围
curl "http://localhost:8000/api/stats/summary?start_date=2026-03-01&end_date=2026-03-15"

# 仅指定开始日期
curl "http://localhost:8000/api/stats/summary?start_date=2026-03-10"

# 仅指定结束日期
curl "http://localhost:8000/api/stats/summary?end_date=2026-03-15"
```

#### 按类别统计
```bash
GET /api/stats/by-category
```

查询参数：
- `period`：时间周期（today/week/month/year/all）
- `transaction_type`：交易类型（expense/income）
- `start_date`：自定义开始日期（YYYY-MM-DD）
- `end_date`：自定义结束日期（YYYY-MM-DD）

返回：
```json
[
  {
    "category": "food",
    "amount": 300.0,
    "percentage": 30.0,
    "count": 10
  }
]
```

示例：
```bash
# 按类别统计（本月支出）
curl "http://localhost:8000/api/stats/by-category?period=month&transaction_type=expense"

# 按类别统计（自定义日期范围）
curl "http://localhost:8000/api/stats/by-category?start_date=2026-03-01&end_date=2026-03-15&transaction_type=expense"
```

#### 获取趋势数据
```bash
GET /api/stats/trends
```

查询参数：
- `period`：时间周期（today/week/month/year/all）
- `days`：天数（默认 30）

返回按日期/周/月分组的统计数据。

## Web 界面使用指南

### 访问 Web 界面

启动服务后，访问：http://localhost:3000

### 主要功能

#### 1. 仪表盘（首页）
- **统计卡片**：显示总支出、总收入、净收入、交易笔数
- **时间范围选择**：支持三种选择模式：
  * **预设范围**：今天、本周、本月、今年、全部
  * **自定义日期**：选择开始日期和结束日期
  * **按月选择**：选择特定月份
- **预算概览**：显示总预算使用情况和进度条
- **各类别预算详情**：显示每个类别的预算使用情况
- **按类别统计**：显示各类别的支出金额和占比
- **快速操作**：管理预算、添加交易、查看详细统计

#### 2. 预算管理页面
- 查看所有预算列表
- 添加新预算
- 编辑现有预算
- 删除预算
- 查看预算使用状态

#### 3. 交易管理
- 通过"添加交易"按钮打开交易对话框
- 填写交易信息（日期、金额、类别、类型、账户、备注）
- 保存交易后自动刷新统计数据

#### 4. 预算管理
- 通过"管理预算"按钮进入预算管理页面
- 添加新预算或编辑现有预算
- 设置预算金额和周期（月度/年度）
- 查看预算使用状态和进度条

#### 5. 详细统计
- 点击"查看详细统计"按钮打开详细统计对话框
- 查看当前时间范围的详细统计数据
- 查看各类别的详细统计信息

### 界面特性

- **响应式设计**：支持桌面和移动设备
- **实时更新**：数据变化后自动刷新
- **直观可视化**：使用进度条和颜色标识状态
- **快速操作**：常用操作一键完成
- **双语支持**：界面支持中文显示

## 构建和运行

### LLM 必需配置

由于系统默认使用 LLM 智能解析，必须先配置 Ollama：

1. 安装 Ollama：
   ```bash
   # macOS
   brew install ollama

   # 或从官网下载：https://ollama.com
   ```

2. 启动 Ollama 服务：
   ```bash
   ollama serve
   ```

3. 下载模型：
   ```bash
   ollama pull llama3.2
   ```

### 快速启动（推荐）

使用一键启动脚本同时启动 API 和 Web 服务：

```bash
./start.sh
```

启动后可访问：
- **Web 界面**：http://localhost:3000
- **API 文档**：http://localhost:8000/docs
- **API 健康检查**：http://localhost:8000/health

### 单独启动各服务

#### 1. CLI 工具

```bash
# 安装依赖
pip install -r requirements.txt

# 使用 Python 入口点
python main.py [命令]

# 或使用可执行脚本
./accord [命令]
```

#### 2. API 服务

```bash
# 安装依赖
cd api
pip install -r requirements.txt

# 开发模式（支持热重载）
python main.py

# 或使用 uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 生产模式
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

#### 3. Web 应用

```bash
# 安装依赖
cd web
npm install

# 开发模式
npm run dev

# 生产构建
npm run build
npm start
```

### 测试

运行预算功能测试：
```bash
python test_budget.py
```

## 当前状态

### CLI 层
- ✅ 项目规格已定义（Accord_spec.yaml）
- ✅ 数据模型已定义
- ✅ 开发阶段已规划
- ✅ 项目结构已创建
- ✅ 核心功能已实现
- ✅ 中英文双语支持
- ✅ LLM 智能解析（Ollama，默认启用）
- ✅ 可执行脚本已创建
- ✅ 代码已优化（移除规则解析器）
- ✅ 数据库路径改为项目目录
- ✅ 记录管理功能（list/delete）
- ✅ 批量操作功能（nl-batch/batch-delete）
- ✅ 预算管理功能完善

### API 层
- ✅ FastAPI 后端服务已实现
- ✅ RESTful API 接口完整
- ✅ Swagger UI 自动文档
- ✅ CORS 配置完成
- ✅ 数据验证（Pydantic）
- ✅ 健康检查端点
- ✅ 交易管理接口
- ✅ 预算管理接口
- ✅ 自然语言查询接口
- ✅ 统计数据接口

### Web 层
- ✅ Next.js 应用已搭建
- ✅ 仪表盘页面已实现
- ✅ 预算管理页面已实现
- ✅ 交易添加对话框已实现
- ✅ 预算管理对话框已实现
- ✅ Tailwind CSS 样式配置
- ✅ TypeScript 类型定义
- ✅ API 客户端集成
- ✅ 响应式设计
- ✅ 状态管理（Zustand）

### 系统集成
- ✅ 一键启动脚本
- ✅ API 和 Web 服务集成
- ✅ 数据库共享
- ✅ LLM 服务集成

## 模块说明

### CLI 层

#### src/cli.py
CLI 命令入口，使用 Click 框架实现：
- `cli()` - 主命令组（默认启用 LLM）
- `add()` - 添加交易（使用参数）
- `nl()` - 自然语言添加交易（使用 LLM 解析）
- `nl-batch()` - 批量自然语言添加交易（使用 LLM 解析，无需引号）
- `ask()` - 查询财务数据（使用 LLM 解析）
- `list()` - 列举交易记录（支持筛选）
- `delete()` - 删除交易记录（支持批量）
- `budget()` - 管理预算（set/update/delete/list）

#### src/db.py
SQLite 数据库操作：
- `init_db()` - 初始化数据库和表
- `insert_transaction()` - 插入交易记录
- `insert_budget()` - 插入预算记录
- `update_budget()` - 更新预算记录
- `get_budget()` - 获取指定预算
- `get_budgets()` - 获取所有预算
- `delete_budget()` - 删除预算记录
- `get_transactions()` - 获取交易记录（支持筛选）
- `delete_transaction()` - 删除交易记录
- `query_db()` - 通用查询函数

#### src/llm_parser.py
LLM 解析器（Ollama 集成）：
- `OllamaParser` - Ollama 解析器类
- `parse_transaction()` - 使用 LLM 解析交易
- `parse_query()` - 使用 LLM 解析查询
- `format_response()` - 使用 LLM 格式化响应
- `get_llm_parser()` - 获取单例实例

#### src/query.py
查询系统（支持中文输出）：
- `execute_query()` - 执行查询并返回结果
- `format_response()` - 格式化响应为自然语言

### API 层

#### api/main.py
FastAPI 应用入口：
- 应用配置和生命周期管理
- CORS 中间件配置
- 路由注册
- 健康检查端点

#### api/models.py
Pydantic 数据模型：
- `TransactionCreate` - 交易创建模型
- `TransactionResponse` - 交易响应模型
- `BudgetCreate` - 预算创建模型
- `BudgetResponse` - 预算响应模型
- `BudgetStatus` - 预算状态模型
- `SummaryStats` - 概览统计模型
- `CategoryStats` - 类别统计模型
- `QueryRequest` - 查询请求模型
- `QueryResponse` - 查询响应模型

#### api/routes/transactions.py
交易管理接口：
- `GET /api/transactions` - 获取交易列表
- `POST /api/transactions` - 添加交易
- `POST /api/transactions/batch` - 批量添加交易
- `DELETE /api/transactions/{id}` - 删除交易

#### api/routes/budgets.py
预算管理接口：
- `GET /api/budgets` - 获取预算列表
- `GET /api/budgets/status` - 获取预算状态
- `GET /api/budgets/{category}/{period}` - 获取指定预算
- `POST /api/budgets` - 设置预算
- `PUT /api/budgets/{category}/{period}` - 更新预算
- `DELETE /api/budgets/{category}/{period}` - 删除预算

#### api/routes/query.py
自然语言查询接口：
- `POST /api/query` - 自然语言查询

#### api/routes/stats.py
统计数据接口：
- `GET /api/stats/summary` - 获取概览统计
- `GET /api/stats/by-category` - 按类别统计
- `GET /api/stats/trends` - 获取趋势数据

### Web 层

#### web/app/page.tsx
首页（仪表盘）：
- 统计卡片（总支出、总收入、净收入、交易笔数）
- 预算概览（总预算、已用、剩余、进度条）
- 各类别预算详情
- 按类别统计
- 快速操作按钮
- 交易添加对话框
- 详细统计对话框

#### web/app/budgets/page.tsx
预算管理页面：
- 预算列表展示
- 预算添加/编辑/删除功能
- 预算状态可视化

#### web/components/BudgetCard.tsx
预算卡片组件：
- 预算信息展示
- 进度条显示
- 编辑和删除按钮

#### web/components/BudgetDialog.tsx
预算对话框组件：
- 预算添加/编辑表单
- 类别选择
- 金额输入
- 周期选择

#### web/components/TransactionDialog.tsx
交易对话框组件：
- 交易添加表单
- 日期选择

#### web/components/DateRangePicker.tsx
日期范围选择组件：
- **预设范围模式**：今天、本周、本月、今年、全部
- **自定义日期模式**：选择开始日期和结束日期
- **按月选择模式**：选择特定月份
- 自动将月份选择转换为日期范围
- 动态更新时间范围标签
- 金额输入
- 类别选择
- 类型选择
- 账户和备注输入

#### web/types/index.ts
TypeScript 类型定义：
- `Transaction` - 交易类型
- `Budget` - 预算类型
- `BudgetStatus` - 预算状态类型
- `SummaryStats` - 概览统计类型
- `CategoryStats` - 类别统计类型
- `ApiResponse` - API 响应类型

#### web/lib/api.ts
API 客户端：
- 交易 API 调用
- 预算 API 调用
- 查询 API 调用
- 统计 API 调用

### 测试脚本

#### test_budget.py
预算功能测试脚本：
- 测试预算设置、获取、更新、删除和列举功能

#### start.sh
一键启动脚本：
- 同时启动 API 和 Web 服务
- 自动检测依赖安装
- 进程管理和清理

## 注意事项

### LLM 配置
1. **Ollama 服务**：必须先启动 Ollama 服务并下载模型才能使用 LLM 功能
2. **模型选择**：推荐使用 `llama3.2` 模型，可获得最佳性能
3. **服务端口**：Ollama 默认运行在 11434 端口

### 数据管理
1. **本地优先**：所有数据存储在项目目录下（`./data/accord.db`），确保隐私和可移植性
2. **数据备份**：定期备份数据库文件，防止数据丢失
3. **数据库初始化**：首次运行时自动创建数据库和表结构

### 开发规范
1. **模块化设计**：各模块职责清晰，便于维护
2. **简单优先**：优先使用简单的实现方案
3. **测试驱动**：每个功能都需要验证测试
4. **代码风格**：遵循 Python PEP 8 和 TypeScript ESLint 规范
5. **版本控制**：使用 Git 进行版本控制，提交前确保代码可运行

### 系统运行
1. **端口占用**：API 服务默认使用 8000 端口，Web 应用默认使用 3000 端口
2. **依赖安装**：首次运行前需安装所有依赖
3. **服务启动顺序**：建议使用 `start.sh` 脚本同时启动所有服务
4. **进程管理**：使用 Ctrl+C 停止服务，脚本会自动清理所有进程

### 功能使用
1. **双语支持**：完整支持中文和英文自然语言
2. **批量操作**：支持批量添加和删除，提高效率
3. **无需引号**：nl-batch 命令无需使用引号，直接输入即可
4. **API 调用**：API 支持 CORS，允许来自 localhost:3000 的请求

### 性能优化
1. **数据库索引**：已为常用查询字段创建索引
2. **API 缓存**：统计接口可考虑添加缓存机制
3. **前端优化**：使用 React.memo 和 useMemo 优化渲染性能
4. **并发处理**：API 服务支持多进程部署

### 安全考虑
1. **输入验证**：所有 API 输入都经过 Pydantic 验证
2. **SQL 注入防护**：使用参数化查询防止 SQL 注入
3. **CORS 配置**：仅允许本地开发环境访问
4. **数据加密**：生产环境应考虑数据库加密

## 相关文档

- **USER_GUIDE.md** - 详细用户操作手册和最佳实践

## 项目优化历史

### v1.0 - 初始版本
- 实现基本的交易记录和查询功能
- 支持中英文双语输入
- 使用规则解析器和 LLM 解析器

### v1.1 - CLI 优化版本
- 移除规则解析器，仅保留 LLM 解析器
- 优化代码结构，减少冗余
- 数据库路径改为项目目录
- 添加记录管理功能（list/delete）
- 添加批量操作功能（nl-batch/batch-delete）
- 完善预算管理功能（set/update/delete/list）
- 改进查询响应格式
- 添加测试脚本

### v2.0 - 全栈版本
- 新增 FastAPI 后端服务
- 实现 RESTful API 接口
- 新增 Next.js 前端应用
- 实现仪表盘页面
- 实现预算管理页面
- 实现 Web 界面的交易和预算管理
- 添加 Swagger UI 自动文档
- 配置 CORS 支持前端调用
- 添加一键启动脚本
- 实现数据统计功能（概览、类别、趋势）
- 完善项目文档（API README、Web README）
- 集成 Tailwind CSS 样式
- 实现 TypeScript 类型安全
- 添加状态管理（Zustand）

### v2.1 - 自定义日期范围功能
- 新增 DateRangePicker 组件
- 支持三种时间选择模式：
  * 预设范围（今天、本周、本月、今年、全部）
  * 自定义日期范围（开始日期和结束日期）
  * 按月选择（选择特定月份）
- 更新 API 接口支持 start_date 和 end_date 参数
- 集成日期选择器到仪表盘页面
- 添加日期范围测试脚本
- 更新项目文档