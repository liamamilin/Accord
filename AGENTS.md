# Accord - 个人财务 CLI 系统

## 项目概述

**Accord** 是一个基于命令行的个人财务管理系统，允许用户记录交易并使用自然语言查询财务数据。该系统支持中英文双语输入，默认使用 LLM（Ollama）进行智能解析，并将结构化数据存储在本地 SQLite 数据库中。

### 核心特性
- **双语支持**：完整的中文和英文自然语言支持
- **本地优先**：所有数据存储在本地 SQLite 数据库中（`./data/accord.db`）
- **自然语言交互**：支持自然语言输入和查询
- **LLM 智能解析**：默认使用 Ollama 本地大模型进行智能解析
- **CLI 界面**：纯命令行界面，无 GUI
- **模块化架构**：清晰的模块分离，易于维护和扩展
- **批量操作**：支持批量添加和删除交易记录
- **记录管理**：支持列举和删除交易记录
- **预算管理**：支持预算的设置、更新、删除和查看

### 技术栈
- **语言**：Python >= 3.10
- **数据库**：SQLite（Python 内置）
- **CLI 框架**：Click >= 8.0.0
- **HTTP 请求**：Requests >= 2.31.0
- **AI/解析**：LLM（Ollama，必需）
- **界面**：CLI（命令行）

## 项目结构

当前项目已完全实现，包含以下文件：

```
Accord/
├── src/
│   ├── __init__.py
│   ├── cli.py            # CLI 命令入口（使用 Click）
│   ├── db.py             # SQLite 数据库操作
│   ├── llm_parser.py     # LLM 解析器（Ollama 集成）
│   └── query.py          # 查询系统（支持中文输出）
├── data/
│   └── accord.db         # SQLite 数据库文件
├── spec/
│   └── Accord_spec.yaml  # 项目规格说明
├── main.py               # Python 入口点
├── accord                # 可执行脚本
├── requirements.txt      # Python 依赖
├── test_budget.py        # 预算功能测试脚本
├── USER_GUIDE.md         # 用户使用指南
├── .gitignore            # Git 忽略配置
└── AGENTS.md             # AI Agent 文档（本文件）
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

项目已完成所有 6 个主要阶段，并新增了记录管理功能：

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

## 构建和运行

### 依赖管理

当前依赖（`requirements.txt`）：
```
click>=8.0.0
requests>=2.31.0
```

安装依赖：
```bash
pip install -r requirements.txt
```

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

### 运行项目

#### 方式一：使用 Python 入口点
```bash
python main.py [命令]
```

#### 方式二：使用可执行脚本（推荐）
```bash
./accord [命令]
```

### 测试

运行预算功能测试：
```bash
python test_budget.py
```

## 当前状态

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

## 模块说明

### src/cli.py
CLI 命令入口，使用 Click 框架实现：
- `cli()` - 主命令组（默认启用 LLM）
- `add()` - 添加交易（使用参数）
- `nl()` - 自然语言添加交易（使用 LLM 解析）
- `nl-batch()` - 批量自然语言添加交易（使用 LLM 解析，无需引号）
- `ask()` - 查询财务数据（使用 LLM 解析）
- `list()` - 列举交易记录（支持筛选）
- `delete()` - 删除交易记录（支持批量）
- `budget()` - 管理预算（set/update/delete/list）

### src/db.py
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

### src/llm_parser.py
LLM 解析器（Ollama 集成）：
- `OllamaParser` - Ollama 解析器类
- `parse_transaction()` - 使用 LLM 解析交易
- `parse_query()` - 使用 LLM 解析查询
- `format_response()` - 使用 LLM 格式化响应
- `get_llm_parser()` - 获取单例实例

### src/query.py
查询系统（支持中文输出）：
- `execute_query()` - 执行查询并返回结果
- `format_response()` - 格式化响应为自然语言

### test_budget.py
预算功能测试脚本：
- 测试预算设置、获取、更新、删除和列举功能

## 注意事项

1. **LLM 配置**：必须先启动 Ollama 服务并下载模型才能使用
2. **本地优先**：所有数据存储在项目目录下（`./data/accord.db`），确保隐私和可移植性
3. **模块化设计**：各模块职责清晰，便于维护
4. **简单优先**：优先使用简单的实现方案
5. **测试驱动**：每个功能都需要验证测试
6. **双语支持**：完整支持中文和英文自然语言
7. **数据安全**：定期备份数据库文件
8. **批量操作**：支持批量添加和删除，提高效率
9. **无需引号**：nl-batch 命令无需使用引号，直接输入即可

## 相关文档

- **USER_GUIDE.md** - 详细用户操作手册和最佳实践

## 项目优化历史

### v1.0 - 初始版本
- 实现基本的交易记录和查询功能
- 支持中英文双语输入
- 使用规则解析器和 LLM 解析器

### v1.1 - 优化版本
- 移除规则解析器，仅保留 LLM 解析器
- 优化代码结构，减少冗余
- 数据库路径改为项目目录
- 添加记录管理功能（list/delete）
- 添加批量操作功能（nl-batch/batch-delete）
- 完善预算管理功能（set/update/delete/list）
- 改进查询响应格式
- 添加测试脚本