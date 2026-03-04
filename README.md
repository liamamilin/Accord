# Accord - 个人财务 CLI 系统

一个基于命令行的个人财务管理系统，使用 LLM（Ollama）进行智能自然语言解析，支持中英文双语输入。

## ✨ 特性

- 🌐 **双语支持** - 完整的中文和英文自然语言输入
- 🧠 **LLM 智能解析** - 使用 Ollama 本地大模型进行智能解析
- 💾 **本地优先** - 所有数据存储在本地 SQLite 数据库
- 🎯 **灵活查询** - 支持各种自然语言查询方式
- 📊 **预算管理** - 完整的预算设置、更新、删除和查询功能
- 📝 **批量操作** - 支持批量添加和删除交易记录
- 🔍 **智能搜索** - 使用 LLM 动态生成 SQL 查询

## 🚀 快速开始

### 环境要求

- Python >= 3.10
- Ollama（用于 LLM 智能解析）

### 安装

1. **克隆项目**

```bash
git clone <repository-url>
cd Accord
```

2. **安装依赖**

```bash
pip install -r requirements.txt
```

3. **配置 Ollama**

```bash
# 安装 Ollama（如果还没有）
brew install ollama  # macOS
# 或从官网下载：https://ollama.com

# 启动 Ollama 服务
ollama serve

# 下载模型
ollama pull llama3.2
```

4. **运行**

```bash
# 使用 Python 入口点
python main.py --help

# 或使用可执行脚本
./accord --help
```

## 📖 使用方法

### 添加交易

#### 方式一：自然语言（推荐）

```bash
# 中文
accord nl "我花了30元买午餐"
accord nl "我赚了5000元工资"

# 英文
accord nl "I spent 30 on lunch"
accord nl "I earned 5000 salary"
```

#### 方式二：批量添加

```bash
# 无需引号，直接输入
accord nl-batch 我今天午餐 15 , 电费 50 , 晚上买菜 15

# 或使用引号
accord nl-batch "Today I spent 30 on lunch, 50 on utilities, and 15 for dinner"
```

#### 方式三：参数方式

```bash
accord add --amount 30 --category food --type expense
accord add --amount 5000 --category salary --type income
```

### 查询财务数据

```bash
# 时间查询
accord ask "今天我花了多少钱？"
accord ask "这个月我花了多少钱？"
accord ask "今年我花了多少钱？"

# 类别查询
accord ask "食物花了多少钱？"
accord ask "交通花了多少钱？"

# 预算查询
accord ask "食物预算还剩多少？"
accord ask "这个月还有多少食物预算？"
accord ask "食物预算是多少？"
```

### 管理交易记录

```bash
# 查看今天的交易
accord list

# 查看指定日期的交易
accord list --date 2026-03-01

# 按类别筛选
accord list --category food

# 按类型筛选
accord list --type expense

# 删除记录
accord delete 1

# 批量删除
accord delete 1 2 3
```

### 预算管理

```bash
# 设置预算（支持中文）
accord budget set 食物 500 月度
accord budget set 交通 300 月度
accord budget set 教育 10000 年度

# 更新预算
accord budget update 食物 600 月度

# 查看所有预算
accord budget list

# 删除预算
accord budget delete 交通 月度
```

## 📁 项目结构

```
Accord/
├── src/
│   ├── __init__.py
│   ├── cli.py            # CLI 命令入口
│   ├── db.py             # SQLite 数据库操作
│   ├── llm_parser.py     # LLM 解析器（Ollama）
│   └── query.py          # 查询系统
├── data/
│   └── accord.db         # SQLite 数据库文件
├── spec/
│   └── Accord_spec.yaml  # 项目规格说明
├── main.py               # Python 入口点
├── accord                # 可执行脚本
├── requirements.txt      # Python 依赖
├── AGENTS.md             # AI Agent 文档
├── USER_GUIDE.md         # 用户使用指南
└── README.md             # 本文件
```

## 🛠️ 技术栈

- **语言**：Python >= 3.10
- **数据库**：SQLite（Python 内置）
- **CLI 框架**：Click >= 8.0.0
- **HTTP 请求**：Requests >= 2.31.0
- **AI/解析**：LLM（Ollama）
- **界面**：CLI（命令行）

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

### 2. 智能查询

- 使用 LLM 动态生成 SQL 查询
- 支持灵活的自然语言表达
- 智能格式化查询结果

### 3. 预算管理

- 设置月度/年度预算
- 实时预算跟踪
- 超支提醒

### 4. 记录管理

- 按日期、类别、类型筛选
- 批量删除功能
- 交易记录查看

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
- [SQLite](https://www.sqlite.org/) - 轻量级数据库

## 💡 提示

1. 确保在使用前启动 Ollama 服务：`ollama serve`
2. 使用明确的金额表达方式，LLM 能更好地识别
3. 定期备份数据库文件：`cp -r data data_backup`
4. 使用 `help_all` 命令查看完整帮助信息

## 📞 支持

如有问题或建议，请提交 Issue 或查看项目文档。