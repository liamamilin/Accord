# Accord - 个人财务管理系统

一个现代化的个人财务管理系统，同时提供 CLI 命令行界面和 Web 图形界面，使用 LLM（Ollama）进行智能自然语言解析，支持中英文双语输入。

## ✨ 特性

### CLI 版本
- 🌐 **双语支持** - 完整的中文和英文自然语言输入
- 🧠 **LLM 智能解析** - 使用 Ollama 本地大模型进行智能解析
- 💾 **本地优先** - 所有数据存储在本地 SQLite 数据库
- 🎯 **灵活查询** - 支持各种自然语言查询方式
- 📊 **预算管理** - 完整的预算设置、更新、删除和查询功能
- 📝 **批量操作** - 支持批量添加和删除交易记录
- 🔍 **智能搜索** - 使用 LLM 动态生成 SQL 查询

### Web 版本
- 🎨 **现代化界面** - 基于 Next.js 14 和 Tailwind CSS 构建
- 📱 **响应式设计** - 支持桌面和移动端
- 📊 **数据可视化** - 直观的图表和进度条
- ⏱️ **时间范围筛选** - 支持今天、本周、本月、今年、全部时间范围
- 💰 **预算管理** - 可视化预算状态，实时显示已用和剩余金额
- 🔔 **实时更新** - 数据变化实时反映到界面

## 🚀 快速开始

### 环境要求

- Python >= 3.10
- Node.js >= 18
- Ollama（用于 LLM 智能解析）

### 一键启动（推荐）

```bash
# 启动整个系统（CLI + Web）
./start.sh
```

这将同时启动：
- 后端 API 服务（端口 8000）
- 前端 Web 应用（端口 3000）

### 单独启动

#### CLI 版本

```bash
# 安装依赖
pip install -r requirements.txt

# 配置 Ollama
ollama serve
ollama pull llama3.2

# 运行 CLI
./accord --help
```

#### Web 版本

```bash
# 启动后端 API
cd api
pip install -r requirements.txt
python main.py

# 启动前端应用
cd web
npm install
npm run dev
```

访问：
- Web 应用：http://localhost:3000
- API 文档：http://localhost:8000/docs

## 📖 使用方法

### CLI 使用

#### 添加交易

```bash
# 自然语言（推荐）
accord nl "我花了30元买午餐"
accord nl "I spent 30 on lunch"

# 批量添加（无需引号）
accord nl-batch 我今天午餐 15 , 电费 50 , 晚上买菜 15

# 参数方式
accord add --amount 30 --category food --type expense
```

#### 查询财务数据

```bash
# 时间查询
accord ask "今天我花了多少钱？"
accord ask "这个月我花了多少钱？"

# 类别查询
accord ask "食物花了多少钱？"

# 预算查询
accord ask "食物预算还剩多少？"
```

#### 预算管理

```bash
# 设置预算（支持中文）
accord budget set 食物 500 月度
accord budget set 交通 300 月度

# 查看所有预算
accord budget list

# 更新预算
accord budget update 食物 600 月度

# 删除预算
accord budget delete 交通 月度
```

#### 管理交易记录

```bash
# 查看今天的交易
accord list

# 按类别筛选
accord list --category food

# 删除记录
accord delete 1

# 批量删除
accord delete 1 2 3
```

### Web 使用

#### 仪表盘

- 查看财务概览（总支出、总收入、净收入、交易笔数）
- 查看预算状态（总预算、已用、剩余、进度条）
- 查看各类别预算详情
- 使用时间范围选择器查看不同时间段的数据

#### 预算管理

- 查看所有预算状态
- 设置新预算（支持中文类别和周期）
- 更新现有预算
- 删除预算

#### 添加交易

- 使用表单添加交易
- 支持支出和收入类型
- 支持所有交易类别

#### 查看统计

- 查看概览统计
- 查看按类别统计
- 切换不同时间范围

## 📁 项目结构

```
Accord/
├── src/                      # CLI 共享代码
│   ├── cli.py               # CLI 命令入口
│   ├── db.py                # SQLite 数据库操作
│   ├── llm_parser.py        # LLM 解析器（Ollama）
│   └── query.py             # 查询系统
├── api/                      # FastAPI 后端
│   ├── main.py              # API 入口
│   ├── models.py            # Pydantic 数据模型
│   ├── requirements.txt     # 后端依赖
│   └── routes/              # API 路由
│       ├── transactions.py  # 交易接口
│       ├── budgets.py       # 预算接口
│       ├── query.py         # 查询接口
│       └── stats.py         # 统计接口
├── web/                      # Next.js 前端
│   ├── app/                 # Next.js App Router
│   │   ├── page.tsx         # 首页/仪表盘
│   │   ├── budgets/page.tsx # 预算管理页面
│   │   ├── layout.tsx       # 布局
│   │   └── globals.css      # 全局样式
│   ├── components/          # React 组件
│   │   ├── BudgetCard.tsx   # 预算卡片
│   │   ├── BudgetDialog.tsx # 预算对话框
│   │   └── TransactionDialog.tsx # 交易对话框
│   ├── lib/                 # 工具函数
│   │   └── api.ts           # API 客户端
│   ├── types/               # TypeScript 类型
│   │   └── index.ts         # 类型定义
│   ├── package.json         # 前端依赖
│   ├── tsconfig.json        # TypeScript 配置
│   └── tailwind.config.ts   # Tailwind CSS 配置
├── data/
│   └── accord.db            # SQLite 数据库文件
├── main.py                  # Python 入口点
├── accord                   # CLI 可执行脚本
├── start.sh                 # 一键启动脚本
├── requirements.txt          # Python 依赖
├── AGENTS.md                # AI Agent 文档
├── USER_GUIDE.md            # 用户使用指南
└── README.md                # 本文件
```

## 🛠️ 技术栈

### CLI 版本
- **语言**：Python >= 3.10
- **数据库**：SQLite（Python 内置）
- **CLI 框架**：Click >= 8.0.0
- **HTTP 请求**：Requests >= 2.31.0
- **AI/解析**：LLM（Ollama）

### Web 版本
- **前端框架**：Next.js 14
- **UI 库**：React 18 + Tailwind CSS
- **后端框架**：FastAPI
- **数据验证**：Pydantic
- **HTTP 客户端**：Axios
- **类型安全**：TypeScript

### 共享
- **AI/解析**：Ollama（LLM）
- **数据库**：SQLite

## 📊 数据模型

### transactions（交易表）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | integer | 主键 |
| date | text | 交易日期（YYYY-MM-DD） |
| amount | real | 金额 |
| category | text | 类别 |
| account | text | 账户（可选） |
| type | text | 类型（expense/income） |
| note | text | 备注（可选） |

### budgets（预算表）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | integer | 主键 |
| category | text | 类别 |
| amount | real | 预算金额 |
| period | text | 周期（monthly/yearly） |

### 支持的类别

| 中文 | 英文 | 说明 |
|------|------|------|
| 食物 | food | 餐饮、食品 |
| 交通 | transport | 交通出行 |
| 娱乐 | entertainment | 娱乐休闲 |
| 购物 | shopping | 购物消费 |
| 水电 | utilities | 水电燃气 |
| 医疗 | health | 医疗保健 |
| 教育 | education | 教育培训 |
| 工资 | salary | 工资收入 |
| 其他 | other | 其他类别 |

## 🎯 核心功能

### 1. LLM 智能解析
- 自动识别交易金额、类别、类型
- 支持中英文双语输入
- 批量解析多条交易
- 动态生成 SQL 查询

### 2. 预算管理
- 设置月度/年度预算
- 实时预算跟踪
- 可视化进度条
- 超支提醒

### 3. 时间范围查询
- 今天、本周、本月、今年、全部
- 所有统计数据支持时间范围筛选

### 4. 数据可视化
- 预算进度条（根据使用率变色）
- 统计卡片
- 按类别统计

## 📚 文档

- **[USER_GUIDE.md](USER_GUIDE.md)** - 详细用户使用指南
- **[AGENTS.md](AGENTS.md)** - AI Agent 开发文档

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📝 许可证

MIT License

## 🔗 相关链接

- [Ollama](https://ollama.com) - 本地大模型运行环境
- [Click](https://click.palletsprojects.com/) - Python CLI 框架
- [FastAPI](https://fastapi.tiangolo.com/) - 现代 Python Web 框架
- [Next.js](https://nextjs.org/) - React 框架
- [SQLite](https://www.sqlite.org/) - 轻量级数据库

## 💡 提示

1. 确保在使用前启动 Ollama 服务：`ollama serve`
2. 使用明确的金额表达方式，LLM 能更好地识别
3. 定期备份数据库文件：`cp -r data data_backup`
4. 使用 `./start.sh` 快速启动整个系统
5. 按 Ctrl+C 停止所有服务

## 📞 支持

如有问题或建议，请提交 Issue 或查看项目文档。