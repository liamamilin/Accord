# Accord 最佳使用指南

## 简介

Accord 是一个基于 LLM 智能解析的个人财务 CLI 系统，支持中英文自然语言输入，让你轻松记录和查询财务数据。

## 快速开始

### 1. 环境准备

在使用 Accord 之前，你需要先启动 Ollama 服务：

```bash
# 启动 Ollama 服务
ollama serve

# 下载模型（如果还没有）
ollama pull llama3.2
```

### 2. 添加第一笔交易

```bash
# 使用自然语言添加交易
accord nl "我花了30元买午餐"

# 或者使用参数添加
accord add --amount 30 --category food --type expense
```

## 核心功能

### 添加交易

#### 单条交易

**推荐格式（中文）：**
```bash
accord nl "我花了30元买午餐"
accord nl "今天午餐15元"
accord nl "电费50块钱"
```

**推荐格式（英文）：**
```bash
accord nl "I spent 30 on lunch"
accord nl "Paid 50 for utilities"
```

**注意：** 使用明确的金额表达方式，LLM 能更好地识别。

#### 批量交易

**推荐格式（中文）：**
```bash
accord nl-batch "我今天花了15块钱吃午餐，50块钱交电费，15块钱买了晚餐"
```

**推荐格式（英文）：**
```bash
accord nl-batch "Today I spent 30 on lunch, 50 on utilities, and 15 for dinner"
```

**提示：** 批量输入时，每笔交易用逗号或"和"分隔，使用完整的表达方式。

### 查看交易记录

```bash
# 查看今天的所有交易
accord list

# 查看指定日期的交易
accord list --date 2026-03-01

# 按类别筛选
accord list --category food
accord list --category utilities

# 按类型筛选
accord list --type expense
accord list --type income

# 组合筛选
accord list --date 2026-03-01 --category food
```

### 删除交易记录

```bash
# 删除单条记录
accord delete 1

# 批量删除多条记录
accord delete 1 2 3

# 系统会显示删除前的确认信息
```

### 查询财务数据

Accord 使用 LLM 智能解析你的问题，并自动生成 SQL 查询来获取数据。你可以用各种自然语言方式提问。

#### 时间范围查询

```bash
# 查询今天的支出
accord ask "今天我花了多少钱？"
accord ask "How much did I spend today?"

# 查询本月的支出
accord ask "这个月我花了多少钱？"
accord ask "本月支出"
accord ask "How much did I spend this month?"

# 查询今年的支出
accord ask "今年我花了多少钱？"
accord ask "How much did I spend this year?"
```

#### 类别查询

```bash
# 查询特定类别的支出
accord ask "食物花了多少钱？"
accord ask "食物支出"
accord ask "交通花了多少钱？"
accord ask "How much did I spend on food?"
accord ask "How much did I spend on transport?"

# 查询本月某类别的支出
accord ask "本月食物支出"
accord ask "这个月交通花了多少钱？"
```

#### 预算查询

```bash
# 查看预算金额
accord ask "食物预算是多少？"
accord ask "预算多少？"

# 查看剩余预算
accord ask "食物预算还剩多少？"
accord ask "这个月还有多少食物预算？"
accord ask "食物预算剩余"

# 检查预算是否超支
accord ask "食物预算超出了吗？"
accord ask "Did I exceed my food budget?"

# 查看预算状态
accord ask "预算状态如何？"
accord ask "What's my budget status?"
```

#### 其他查询

```bash
# 查询收入
accord ask "这个月收入多少？"
accord ask "工资收入"

# 复合查询
accord ask "本月食物支出占总支出的比例？"
accord ask "哪些类别花费最多？"
```

**提示：** ask 命令使用 LLM 动态生成 SQL 查询，支持灵活的自然语言表达。如果遇到无法识别的问题，尝试换个说法。

### 预算管理

#### 设置预算

```bash
# 设置月度预算
accord budget set food 500 monthly
accord budget set transport 200 monthly
accord budget set entertainment 300 monthly

# 设置年度预算
accord budget set education 1000 yearly
accord budget set travel 5000 yearly
```

#### 更新预算

```bash
# 更新现有预算
accord budget update food 600 monthly
accord budget update transport 250 monthly
```

#### 查看预算

```bash
# 列出所有预算
accord budget list

# 输出示例：
# 预算列表:
# ------------------------------------------------------------
# 类别              周期         金额             
# ------------------------------------------------------------
# 食物              月度         ¥500.00        
# 交通              月度         ¥200.00        
# 娱乐              月度         ¥300.00        
# ------------------------------------------------------------
# 共 3 个预算
```

#### 删除预算

```bash
# 删除预算（需要确认）
accord budget delete food monthly

# 系统会显示确认信息：
# 即将删除以下预算:
#   类别: 食物
#   金额: ¥500.00
#   周期: 月度
# 
# 确认删除？ [y/N]:
```

#### 预算查询

```bash
# 检查预算是否超支
accord ask "食物预算超出了吗？"
accord ask "Did I exceed my food budget?"

# 查看预算状态
accord ask "预算状态如何？"
accord ask "What's my budget status?"

# 查询特定类别的预算使用情况
accord ask "本月食物预算使用情况？"
```

## 交易类别

Accord 支持以下交易类别：

| 类别 | 英文 | 说明 |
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

## 使用技巧

### 1. 输入格式优化

**好的输入示例：**
- ✅ "我花了30元买午餐"
- ✅ "Today I spent 30 on lunch"
- ✅ "电费50块钱"
- ✅ "Paid 50 for utilities"

**不好的输入示例：**
- ❌ "午餐 30" （缺少动词和单位）
- ❌ "30 lunch" （缺少动词）
- ❌ "电费50" （建议加上"元"或"块钱"）

### 2. 批量输入技巧

使用批量输入时，确保每笔交易的表达完整：

```bash
# 推荐：每笔交易都有完整的表达
accord nl-batch "我今天花了15块钱吃午餐，50块钱交电费，15块钱买了晚餐"

# 避免：表达不完整
accord nl-batch "午餐15，电费50，晚餐15"
```

### 3. 查询技巧

ask 命令使用 LLM 智能生成 SQL 查询，支持灵活的自然语言表达：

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

# 复合查询
accord ask "本月食物支出"
accord ask "食物预算剩余"

**提示：** 如果某个问题无法识别，尝试换个说法。LLM 会根据你的问题动态生成 SQL 查询。
```

### 4. 管理记录

定期查看和清理记录：

```bash
# 每天查看交易记录
accord list

# 删除错误的记录
accord delete <id>

# 按类别查看支出
accord list --category food
```

## 常见问题

### Q: 为什么 LLM 无法识别我的输入？

A: 确保输入格式清晰完整：
- 包含动词："我花了"、"I spent"
- 包含金额："30元"、"30 dollars"
- 包含明确的交易描述

### Q: ask 命令如何工作？

A: ask 命令使用 LLM 智能解析你的问题，并自动生成 SQL 查询来获取数据：
1. 你提出自然语言问题
2. LLM 分析问题并生成 SQL 查询
3. 执行 SQL 查询获取数据
4. LLM 将结果格式化为友好的中文回复

```bash
# 灵活的查询方式
accord ask "今天我花了多少钱？"
accord ask "这个月还有多少食物预算？"
accord ask "食物预算剩余"
```

### Q: ask 命令支持哪些问题？

A: ask 命令支持各种财务相关查询：
- 时间范围：今天、本月、今年
- 类别查询：特定类别的支出
- 预算查询：预算金额、剩余预算、预算状态
- 复合查询：多种条件的组合

如果某个问题无法识别，尝试换个说法。

### Q: 批量输入时只识别了一条交易？

A: 检查输入格式，确保每笔交易都有完整的表达：
```bash
# 好的格式
accord nl-batch "我今天花了15块钱吃午餐，50块钱交电费，15块钱买了晚餐"

# 每笔交易都用逗号分隔，并且都有完整的"花了"、"块钱"等关键词
```

### Q: 如何查看所有的命令？

A: 使用帮助命令：
```bash
accord --help
accord help_all
```

### Q: 数据库存储在哪里？

A: 数据库存储在项目目录下的 `data/accord.db` 文件中。

### Q: 如何备份我的数据？

A: 直接复制 `data/` 目录即可：
```bash
cp -r data data_backup
```

### Q: 如何管理预算？

A: 使用预算管理命令：
```bash
# 设置预算
accord budget set food 500 monthly

# 更新预算
accord budget update food 600 monthly

# 查看所有预算
accord budget list

# 删除预算
accord budget delete food monthly

# 检查预算状态
accord ask "预算状态如何？"
accord ask "食物预算超出了吗？"
```

### Q: 预算周期有哪些？

A: 支持两种预算周期：
- `monthly` - 月度预算
- `yearly` - 年度预算

### Q: 如何查看预算帮助？

A: 使用帮助命令：
```bash
accord budget --help
accord budget set --help
accord budget update --help
accord budget delete --help
accord budget list --help
```

## 高级用法

### 组合查询

```bash
# 查看指定日期的特定类别支出
accord list --date 2026-03-01 --category food

# 查看特定类型的所有交易
accord list --type income
```

### 批量操作

```bash
# 快速添加多笔相关交易
accord nl-batch "我今天花了20元买早餐，30元买午餐，40元买晚餐"

# 批量删除重复记录
accord delete 1 2 3
```

### 预算跟踪

```bash
# 设置多个预算
accord budget set food 500 monthly
accord budget set transport 200 monthly
accord budget set entertainment 300 monthly

# 查看所有预算
accord budget list

# 使用 ask 命令检查预算
accord ask "预算状态如何？"
accord ask "食物预算超出了吗？"
accord ask "食物预算还剩多少？"
accord ask "这个月还有多少食物预算？"

# 调整预算
accord budget update food 600 monthly
accord budget delete entertainment monthly
```

## 最佳实践

1. **每天记录**：养成每天记录交易的习惯，避免遗漏
2. **使用批量输入**：对于同一天的多次消费，使用 `nl-batch` 一次性记录
3. **定期检查**：每周或每月查看交易记录，确保准确性
4. **设置预算**：为主要消费类别设置预算，控制支出
5. **备份数据**：定期备份数据库，防止数据丢失
6. **预算管理**：合理设置预算，跟踪消费，避免超支

## 命令速查表

| 命令 | 说明 | 示例 |
|------|------|------|
| `nl <text>` | 添加单条交易 | `accord nl "我花了30元买午餐"` |
| `nl-batch <text>` | 添加多条交易 | `accord nl-batch "午餐15，电费50，晚餐15"` |
| `list` | 查看今天交易 | `accord list` |
| `list --date <date>` | 查看指定日期 | `accord list --date 2026-03-01` |
| `list --category <cat>` | 按类别筛选 | `accord list --category food` |
| `delete <id>` | 删除记录 | `accord delete 1` |
| `delete <id1> <id2> ...` | 批量删除 | `accord delete 1 2 3` |
| `ask <question>` | 查询财务（智能 SQL 生成） | `accord ask "今天我花了多少钱？"` |
|  | 查询本月支出 | `accord ask "这个月我花了多少钱？"` |
|  | 查询类别支出 | `accord ask "食物花了多少钱？"` |
|  | 查询剩余预算 | `accord ask "食物预算还剩多少？"` |
|  | 查询预算金额 | `accord ask "食物预算是多少？"` |
| `budget set <cat> <amount> <period>` | 设置预算 | `accord budget set food 500 monthly` |
| `budget update <cat> <amount> <period>` | 更新预算 | `accord budget update food 600 monthly` |
| `budget list` | 查看预算 | `accord budget list` |
| `budget delete <cat> <period>` | 删除预算 | `accord budget delete food monthly` |
| `help_all` | 查看帮助 | `accord help_all` |

## 支持

如有问题或建议，请查看项目文档或提交 Issue。