import click
from datetime import datetime
from db import (init_db, insert_transaction, insert_budget, 
                get_transactions, delete_transaction,
                update_budget, get_budgets, get_budget, delete_budget)
from query import execute_query, execute_sql_query, format_response
from llm_parser import get_llm_parser


@click.group()
def cli():
    """Accord - 个人财务管理系统（基于 LLM 智能解析）"""
    llm_parser = get_llm_parser()
    if llm_parser is None:
        click.echo("⚠️  无法连接到 Ollama，请确保 Ollama 已启动")
        click.echo("   启动方法: ollama serve")
        click.echo("   下载模型: ollama pull llama3.2")
        return
    click.echo("✓ LLM 智能解析模式已启用")
    init_db()


@cli.command()
@click.option('--amount', type=float, required=True, help='交易金额')
@click.option('--category', type=str, required=True, help='交易类别')
@click.option('--type', type=click.Choice(['expense', 'income']), required=True, help='交易类型（expense支出/income收入）')
@click.option('--account', type=str, default=None, help='账户名称')
@click.option('--note', type=str, default=None, help='备注')
@click.option('--date', type=str, default=None, help='交易日期（YYYY-MM-DD）')
def add(amount, category, type, account, note, date):
    """添加交易记录"""
    # 验证金额
    if amount <= 0:
        click.echo("✗ 金额必须大于 0")
        return
    
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    
    transaction_id = insert_transaction(date, amount, category, account, type, note)
    click.echo(f"✓ 交易已添加（ID: {transaction_id}）")


@cli.command()
@click.argument('text', nargs=-1, type=str)
def nl(text):
    """使用自然语言添加交易（支持中英文）"""
    llm_parser = get_llm_parser()
    if not llm_parser:
        click.echo("✗ LLM 解析器不可用")
        return
    
    # 拼接所有参数
    text = ' '.join(text)
    
    parsed = llm_parser.parse_transaction(text)
    if parsed is None:
        click.echo("✗ LLM 解析失败")
        return
    
    if parsed['amount'] is None:
        click.echo("✗ 无法从输入中解析金额")
        return
    
    # 验证金额
    if parsed['amount'] <= 0:
        click.echo("✗ 金额必须大于 0")
        return
    
    date = datetime.now().strftime('%Y-%m-%d')
    transaction_id = insert_transaction(
        date,
        parsed['amount'],
        parsed['category'],
        parsed['account'],
        parsed['type'],
        parsed['note']
    )
    
    click.echo(f"✓ 交易已添加（ID: {transaction_id}）")
    click.echo(f"  金额: ¥{parsed['amount']:.2f}")
    click.echo(f"  类别: {parsed['category']}")
    click.echo(f"  类型: {parsed['type']}")


@cli.command()
@click.argument('text', nargs=-1, type=str)
def nl_batch(text):
    """使用自然语言添加多条交易（支持中英文）"""
    llm_parser = get_llm_parser()
    if not llm_parser:
        click.echo("✗ LLM 解析器不可用")
        return
    
    # 拼接所有参数
    text = ' '.join(text)
    
    transactions = llm_parser.parse_transactions(text)
    if transactions is None:
        click.echo("✗ LLM 解析失败")
        return
    
    if not transactions:
        click.echo("✗ 无法从输入中解析到有效交易")
        return
    
    date = datetime.now().strftime('%Y-%m-%d')
    success_count = 0
    
    for parsed in transactions:
        if parsed['amount'] is None:
            continue
        
        # 验证金额
        if parsed['amount'] <= 0:
            click.echo(f"✗ 跳过无效交易（金额必须大于 0）")
            continue
        
        transaction_id = insert_transaction(
            date,
            parsed['amount'],
            parsed['category'],
            parsed['account'],
            parsed['type'],
            parsed['note']
        )
        success_count += 1
        click.echo(f"✓ 交易已添加（ID: {transaction_id}）")
        click.echo(f"  金额: ¥{parsed['amount']:.2f}")
        click.echo(f"  类别: {parsed['category']}")
        click.echo(f"  类型: {parsed['type']}")
        click.echo()
    
    click.echo(f"✓ 成功添加 {success_count} 条交易记录")


@cli.command()
@click.argument('question', type=str)
def ask(question):
    """询问财务相关问题（支持中英文，使用 LLM 生成 SQL 查询）"""
    llm_parser = get_llm_parser()
    if not llm_parser:
        click.echo("✗ LLM 解析器不可用")
        return
    
    # 使用 LLM 生成 SQL 查询
    sql_query = llm_parser.generate_sql_query(question)
    if sql_query is None:
        click.echo("✗ LLM 解析失败")
        return
    
    # 执行 SQL 查询
    result = execute_sql_query(sql_query['sql'], tuple(sql_query.get('params', [])))
    
    # 使用 LLM 格式化结果
    response = llm_parser.format_response(result, question)
    
    click.echo(response)


@cli.group('budget')
def budget():
    """预算管理"""
    pass


@budget.command('set')
@click.argument('category', type=str)
@click.argument('amount', type=float)
@click.argument('period', type=str)
def budget_set(category, amount, period):
    """设置新预算
    
    用法: budget set <类别> <金额> <周期>
    
    示例: budget set food 500 monthly
    示例: budget set 食物 500 月度
    """
    # 转换中文周期为英文
    # 转换中文周期为英文
    period_map = {
        '月度': 'monthly',
        'monthly': 'monthly',
        '年度': 'yearly',
        'yearly': 'yearly'
    }
    
    if period not in period_map:
        click.echo("✗ 周期必须是 月度/monthly 或 年度/yearly")
        return
    
    period = period_map[period]
    
    # 转换中文类别为英文
    category_map = {
        '食物': 'food',
        'food': 'food',
        '交通': 'transport',
        'transport': 'transport',
        '娱乐': 'entertainment',
        'entertainment': 'entertainment',
        '购物': 'shopping',
        'shopping': 'shopping',
        '水电': 'utilities',
        'utilities': 'utilities',
        '医疗': 'health',
        'health': 'health',
        '教育': 'education',
        'education': 'education',
        '工资': 'salary',
        'salary': 'salary',
        '其他': 'other',
        'other': 'other'
    }
    
    if category not in category_map:
        click.echo(f"✗ 未知的类别: {category}")
        return
    
    category = category_map[category]
    
    budget_id = insert_budget(category, amount, period)
    
    category_names = {
        'food': '食物',
        'transport': '交通',
        'entertainment': '娱乐',
        'shopping': '购物',
        'utilities': '水电',
        'health': '医疗',
        'education': '教育',
        'salary': '工资',
        'other': '其他'
    }
    
    chinese_category = category_names.get(category, category)
    chinese_period = '月度' if period == 'monthly' else '年度'
    
    click.echo(f"✓ 预算已设置")
    click.echo(f"  类别: {chinese_category}")
    click.echo(f"  金额: ¥{amount:.2f}")
    click.echo(f"  周期: {chinese_period}")


@budget.command('update')
@click.argument('category', type=str)
@click.argument('amount', type=float)
@click.argument('period', type=str)
def budget_update(category, amount, period):
    """更新现有预算
    
    用法: budget update <类别> <金额> <周期>
    
    示例: budget update food 600 monthly
    示例: budget update 食物 600 月度
    """
    # 转换中文周期为英文
    period_map = {
        '月度': 'monthly',
        'monthly': 'monthly',
        '年度': 'yearly',
        'yearly': 'yearly'
    }
    
    if period not in period_map:
        click.echo("✗ 周期必须是 月度/monthly 或 年度/yearly")
        return
    
    period = period_map[period]
    
    # 转换中文类别为英文
    category_map = {
        '食物': 'food',
        'food': 'food',
        '交通': 'transport',
        'transport': 'transport',
        '娱乐': 'entertainment',
        'entertainment': 'entertainment',
        '购物': 'shopping',
        'shopping': 'shopping',
        '水电': 'utilities',
        'utilities': 'utilities',
        '医疗': 'health',
        'health': 'health',
        '教育': 'education',
        'education': 'education',
        '工资': 'salary',
        'salary': 'salary',
        '其他': 'other',
        'other': 'other'
    }
    
    if category not in category_map:
        click.echo(f"✗ 未知的类别: {category}")
        return
    
    category = category_map[category]
    
    # 检查预算是否存在
    existing = get_budget(category, period)
    if not existing:
        click.echo(f"✗ 未找到类别为 '{category}'、周期为 '{period}' 的预算")
        click.echo(f"  提示: 使用 'budget set {category} {amount} {period}' 创建新预算")
        return
    
    # 更新预算
    if update_budget(category, amount, period):
        category_names = {
            'food': '食物',
            'transport': '交通',
            'entertainment': '娱乐',
            'shopping': '购物',
            'utilities': '水电',
            'health': '医疗',
            'education': '教育',
            'salary': '工资',
            'other': '其他'
        }
        
        chinese_category = category_names.get(category, category)
        chinese_period = '月度' if period == 'monthly' else '年度'
        
        click.echo(f"✓ 预算已更新")
        click.echo(f"  类别: {chinese_category}")
        click.echo(f"  旧金额: ¥{existing['amount']:.2f}")
        click.echo(f"  新金额: ¥{amount:.2f}")
        click.echo(f"  周期: {chinese_period}")
    else:
        click.echo("✗ 预算更新失败")


@budget.command('delete')
@click.argument('category', type=str)
@click.argument('period', type=str)
def budget_delete(category, period):
    """删除预算
    
    用法: budget delete <类别> <周期>
    
    示例: budget delete food monthly
    示例: budget delete 食物 月度
    """
    # 转换中文周期为英文
    period_map = {
        '月度': 'monthly',
        'monthly': 'monthly',
        '年度': 'yearly',
        'yearly': 'yearly'
    }
    
    if period not in period_map:
        click.echo("✗ 周期必须是 月度/monthly 或 年度/yearly")
        return
    
    period = period_map[period]
    
    # 转换中文类别为英文
    category_map = {
        '食物': 'food',
        'food': 'food',
        '交通': 'transport',
        'transport': 'transport',
        '娱乐': 'entertainment',
        'entertainment': 'entertainment',
        '购物': 'shopping',
        'shopping': 'shopping',
        '水电': 'utilities',
        'utilities': 'utilities',
        '医疗': 'health',
        'health': 'health',
        '教育': 'education',
        'education': 'education',
        '工资': 'salary',
        'salary': 'salary',
        '其他': 'other',
        'other': 'other'
    }
    
    if category not in category_map:
        click.echo(f"✗ 未知的类别: {category}")
        return
    
    category = category_map[category]
    
    # 检查预算是否存在
    existing = get_budget(category, period)
    if not existing:
        click.echo(f"✗ 未找到类别为 '{category}'、周期为 '{period}' 的预算")
        return
    
    # 确认删除
    category_names = {
        'food': '食物',
        'transport': '交通',
        'entertainment': '娱乐',
        'shopping': '购物',
        'utilities': '水电',
        'health': '医疗',
        'education': '教育',
        'salary': '工资',
        'other': '其他'
    }
    
    chinese_category = category_names.get(category, category)
    chinese_period = '月度' if period == 'monthly' else '年度'
    
    click.echo(f"\n即将删除以下预算:")
    click.echo(f"  类别: {chinese_category}")
    click.echo(f"  金额: ¥{existing['amount']:.2f}")
    click.echo(f"  周期: {chinese_period}")
    
    if click.confirm('\n确认删除？'):
        if delete_budget(category, period):
            click.echo(f"✓ 预算已删除")
        else:
            click.echo("✗ 预算删除失败")
    else:
        click.echo("✓ 已取消删除")


@budget.command('list')
def budget_list():
    """列出所有预算
    
    用法: budget list
    """
    budgets = get_budgets()
    
    if not budgets:
        click.echo("✗ 当前没有设置任何预算")
        return
    
    category_names = {
        'food': '食物',
        'transport': '交通',
        'entertainment': '娱乐',
        'shopping': '购物',
        'utilities': '水电',
        'health': '医疗',
        'education': '教育',
        'salary': '工资',
        'other': '其他'
    }
    
    click.echo("\n预算列表:")
    click.echo("-" * 60)
    click.echo(f"{'类别':<15} {'周期':<10} {'金额':<15}")
    click.echo("-" * 60)
    
    for budget in budgets:
        chinese_category = category_names.get(budget['category'], budget['category'])
        chinese_period = '月度' if budget['period'] == 'monthly' else '年度'
        click.echo(f"{chinese_category:<15} {chinese_period:<10} ¥{budget['amount']:<14.2f}")
    
    click.echo("-" * 60)
    click.echo(f"共 {len(budgets)} 个预算")


@cli.command()
@click.option('--date', type=str, default=None, help='日期（YYYY-MM-DD），默认为今天')
@click.option('--category', type=str, default=None, help='类别筛选')
@click.option('--type', type=click.Choice(['expense', 'income']), default=None, help='类型筛选')
def list(date, category, type):
    """列举交易记录"""
    # 如果没有指定日期，默认为今天
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    
    transactions = get_transactions(date=date, category=category, transaction_type=type)
    
    if not transactions:
        click.echo("✗ 没有找到符合条件的交易记录")
        return
    
    # 显示交易记录
    click.echo(f"\n交易记录（日期: {date}）:")
    click.echo("-" * 80)
    click.echo(f"{'ID':<5} {'日期':<12} {'金额':<10} {'类别':<15} {'类型':<8} {'备注'}")
    click.echo("-" * 80)
    
    category_names = {
        'food': '食物',
        'transport': '交通',
        'entertainment': '娱乐',
        'shopping': '购物',
        'utilities': '水电',
        'health': '医疗',
        'education': '教育',
        'salary': '工资',
        'other': '其他'
    }
    
    type_names = {
        'expense': '支出',
        'income': '收入'
    }
    
    for t in transactions:
        category_name = category_names.get(t['category'], t['category'])
        type_name = type_names.get(t['type'], t['type'])
        note = t['note'] if t['note'] else '-'
        click.echo(f"{t['id']:<5} {t['date']:<12} ¥{t['amount']:<8.2f} {category_name:<15} {type_name:<8} {note}")
    
    click.echo("-" * 80)
    click.echo(f"共 {len(transactions)} 条记录")


@cli.command()
@click.argument('transaction_ids', nargs=-1, type=int)
def delete(transaction_ids):
    """删除交易记录（支持批量删除，多个 ID 用空格分隔）"""
    if not transaction_ids:
        click.echo("✗ 请指定要删除的交易 ID")
        return
    
    # 获取所有交易记录
    transactions = get_transactions()
    transaction_dict = {t['id']: t for t in transactions}
    
    # 检查哪些 ID 存在
    existing_ids = []
    missing_ids = []
    
    for tid in transaction_ids:
        if tid in transaction_dict:
            existing_ids.append(tid)
        else:
            missing_ids.append(tid)
    
    if missing_ids:
        click.echo(f"✗ 未找到以下 ID 的交易记录: {', '.join(map(str, missing_ids))}")
    
    if not existing_ids:
        return
    
    # 显示将要删除的记录
    category_names = {
        'food': '食物',
        'transport': '交通',
        'entertainment': '娱乐',
        'shopping': '购物',
        'utilities': '水电',
        'health': '医疗',
        'education': '教育',
        'salary': '工资',
        'other': '其他'
    }
    
    type_names = {
        'expense': '支出',
        'income': '收入'
    }
    
    click.echo(f"\n即将删除以下 {len(existing_ids)} 条记录:")
    click.echo("-" * 80)
    
    for tid in existing_ids:
        t = transaction_dict[tid]
        category_name = category_names.get(t['category'], t['category'])
        type_name = type_names.get(t['type'], t['type'])
        note = t['note'] if t['note'] else '-'
        click.echo(f"  ID: {t['id']}, 日期: {t['date']}, 金额: ¥{t['amount']:.2f}, 类别: {category_name}, 备注: {note}")
    
    click.echo("-" * 80)
    
    # 确认删除
    if click.confirm(f'\n确认删除以上 {len(existing_ids)} 条记录？'):
        success_count = 0
        for tid in existing_ids:
            if delete_transaction(tid):
                success_count += 1
        
        if success_count == len(existing_ids):
            click.echo(f"✓ 成功删除 {success_count} 条交易记录")
        else:
            click.echo(f"✗ 删除了 {success_count}/{len(existing_ids)} 条记录")
    else:
        click.echo("✓ 已取消删除")


@cli.command(name='help_all')
def help_all_command():
    """显示所有可用命令"""
    click.echo("""
Accord - 个人财务管理系统（基于 LLM 智能解析）

使用前请确保:
  1. 启动 Ollama: ollama serve
  2. 下载模型: ollama pull llama3.2

命令:
  add              使用参数添加交易
  nl <text>        使用自然语言添加单条交易
  nl_batch <text>  使用自然语言添加多条交易
  list             列举交易记录
  delete <ids>     删除交易记录（支持批量，多个 ID 用空格分隔）
  ask <question>   询问财务相关问题
  budget <cmd>     管理预算（set/update/delete/list）
  help_all         显示此帮助信息

示例（英文）:
  # 添加交易
  accord add --amount 30 --category food --type expense
  accord nl "I spent 30 on lunch"
  accord nl_batch "Today I spent 30 on lunch, 50 on utilities, and 15 for dinner"
  
  # 查询
  accord ask "How much did I spend today?"
  accord ask "How much did I spend this month?"
  accord ask "How much did I spend on food?"
  accord ask "Did I exceed my food budget?"
  
  # 管理交易记录
  accord list
  accord list --date 2026-03-01
  accord list --category food
  accord delete 1
  accord delete 1 2 3
  
  # 预算管理
  accord budget set food 500 monthly
  accord budget update food 600 monthly
  accord budget list
  accord budget delete food monthly

示例（中文）:
  # 添加交易
  accord nl "我花了30元买午餐"
  accord nl_batch "我今天花了15块钱吃午餐，50块钱交电费，15块钱买了晚餐"
  
  # 查询
  accord ask "今天我花了多少钱？"
  accord ask "这个月我花了多少钱？"
  accord ask "食物花了多少钱？"
  accord ask "食物预算超出了吗？"
  
  # 管理交易记录
  accord list
  accord list --date 2026-03-01
  accord list --category food
  accord delete 1
  accord delete 1 2 3
  
  # 预算管理
  accord budget set 食物 500 monthly
  accord budget update 食物 600 monthly
  accord budget list
  accord budget delete 食物 monthly
    """)


def main():
    """Entry point for the CLI"""
    cli(obj={}, standalone_mode=False)


if __name__ == '__main__':
    main()