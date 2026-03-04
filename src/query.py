from datetime import datetime
from typing import Dict, Any
from db import query_db


def execute_query(query_params: Dict[str, Any]) -> Dict[str, Any]:
    """Execute a structured query and return results."""
    query_type = query_params['type']
    params = query_params.get('params', {})
    
    now = datetime.now()
    current_month = now.month
    current_year = now.year
    
    chinese_months = ['一月', '二月', '三月', '四月', '五月', '六月', 
                     '七月', '八月', '九月', '十月', '十一月', '十二月']
    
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
    
    def get_chinese_category(category: str) -> str:
        return category_names.get(category, category)
    
    result = {
        'type': query_type,
        'data': None,
        'message': None
    }
    
    if query_type == 'total_expense_today':
        today = now.strftime('%Y-%m-%d')
        total = query_db("""
            SELECT SUM(amount) as total
            FROM transactions
            WHERE type = 'expense'
            AND date = ?
        """, (today,))
        total = total[0]['total'] if total and total[0]['total'] else 0.0
        result['data'] = {'total': total, 'date': today}
        result['message'] = f"今天的总支出: ¥{total:.2f}"
    
    elif query_type == 'total_expense_month':
        total = query_db("""
            SELECT SUM(amount) as total
            FROM transactions
            WHERE type = 'expense'
            AND strftime('%m', date) = ?
            AND strftime('%Y', date) = ?
        """, (f"{current_month:02d}", str(current_year)))
        total = total[0]['total'] if total and total[0]['total'] else 0.0
        result['data'] = {'total': total, 'month': current_month, 'year': current_year}
        result['message'] = f"{current_year}年{chinese_months[current_month-1]}总支出: ¥{total:.2f}"
    
    elif query_type == 'total_expense_year':
        total = query_db("""
            SELECT SUM(amount) as total
            FROM transactions
            WHERE type = 'expense'
            AND strftime('%Y', date) = ?
        """, (str(current_year),))
        total = total[0]['total'] if total and total[0]['total'] else 0.0
        result['data'] = {'total': total, 'year': current_year}
        result['message'] = f"{current_year}年总支出: ¥{total:.2f}"
    
    elif query_type == 'category_spending':
        category = params.get('category')
        if category:
            spending = query_db("""
                SELECT SUM(amount) as total
                FROM transactions
                WHERE type = 'expense'
                AND category = ?
                AND strftime('%m', date) = ?
                AND strftime('%Y', date) = ?
            """, (category, f"{current_month:02d}", str(current_year)))
            total = spending[0]['total'] if spending and spending[0]['total'] else 0.0
            result['data'] = {'category': category, 'total': total, 'month': current_month, 'year': current_year}
            chinese_category = get_chinese_category(category)
            result['message'] = f"{current_year}年{chinese_months[current_month-1]}{chinese_category}类目支出: ¥{total:.2f}"
        else:
            result['message'] = "请指定类别"
    
    elif query_type == 'budget_exceeded':
        category = params.get('category')
        if category:
            budget = query_db("SELECT * FROM budgets WHERE category = ? AND period = ?", (category, 'monthly'))
            if budget:
                budget = budget[0]
                actual = query_db("""
                    SELECT SUM(amount) as total
                    FROM transactions
                    WHERE type = 'expense'
                    AND category = ?
                    AND strftime('%m', date) = ?
                    AND strftime('%Y', date) = ?
                """, (category, f"{current_month:02d}", str(current_year)))
                actual = actual[0]['total'] if actual and actual[0]['total'] else 0.0
                exceeded = actual > budget['amount']
                chinese_category = get_chinese_category(category)
                result['data'] = {'category': category, 'budget': budget['amount'], 'actual': actual, 'exceeded': exceeded}
                if exceeded:
                    result['message'] = f"是的，您的{chinese_category}预算已超出 ¥{actual - budget['amount']:.2f}"
                else:
                    result['message'] = f"没有，您的{chinese_category}预算在范围内。已消费 ¥{actual:.2f} / ¥{budget['amount']:.2f}"
            else:
                chinese_category = get_chinese_category(category)
                result['message'] = f"未设置{chinese_category}预算"
        else:
            budgets = query_db("SELECT * FROM budgets WHERE period = 'monthly'")
            exceeded_budgets = []
            for budget in budgets:
                actual = query_db("""
                    SELECT SUM(amount) as total
                    FROM transactions
                    WHERE type = 'expense'
                    AND category = ?
                    AND strftime('%m', date) = ?
                    AND strftime('%Y', date) = ?
                """, (budget['category'], f"{current_month:02d}", str(current_year)))
                actual = actual[0]['total'] if actual and actual[0]['total'] else 0.0
                if actual > budget['amount']:
                    exceeded_budgets.append({
                        'category': budget['category'],
                        'budget': budget['amount'],
                        'actual': actual,
                        'over': actual - budget['amount']
                    })
            
            if exceeded_budgets:
                result['data'] = exceeded_budgets
                result['message'] = "超出预算的类别:\n" + "\n".join([
                    f"  - {get_chinese_category(b['category'])}: ¥{b['actual']:.2f} / ¥{b['budget']:.2f} (超出 ¥{b['over']:.2f})"
                    for b in exceeded_budgets
                ])
            else:
                result['message'] = "本月没有超出预算。"
    
    elif query_type == 'budget_status':
        category = params.get('category')
        if category:
            budget = query_db("SELECT * FROM budgets WHERE category = ? AND period = ?", (category, 'monthly'))
            if budget:
                budget = budget[0]
                actual = query_db("""
                    SELECT SUM(amount) as total
                    FROM transactions
                    WHERE type = 'expense'
                    AND category = ?
                    AND strftime('%m', date) = ?
                    AND strftime('%Y', date) = ?
                """, (category, f"{current_month:02d}", str(current_year)))
                actual = actual[0]['total'] if actual and actual[0]['total'] else 0.0
                percentage = (actual / budget['amount'] * 100) if budget['amount'] > 0 else 0
                chinese_category = get_chinese_category(category)
                result['data'] = {'category': category, 'budget': budget['amount'], 'actual': actual, 'percentage': percentage}
                result['message'] = f"{chinese_category}预算: ¥{actual:.2f} / ¥{budget['amount']:.2f} ({percentage:.1f}%)"
            else:
                chinese_category = get_chinese_category(category)
                result['message'] = f"未设置{chinese_category}预算"
        else:
            budgets = query_db("SELECT * FROM budgets WHERE period = 'monthly'")
            status_list = []
            for budget in budgets:
                actual = query_db("""
                    SELECT SUM(amount) as total
                    FROM transactions
                    WHERE type = 'expense'
                    AND category = ?
                    AND strftime('%m', date) = ?
                    AND strftime('%Y', date) = ?
                """, (budget['category'], f"{current_month:02d}", str(current_year)))
                actual = actual[0]['total'] if actual and actual[0]['total'] else 0.0
                percentage = (actual / budget['amount'] * 100) if budget['amount'] > 0 else 0
                status_list.append({
                    'category': budget['category'],
                    'budget': budget['amount'],
                    'actual': actual,
                    'percentage': percentage
                })
            
            result['data'] = status_list
            if status_list:
                result['message'] = "预算状态:\n" + "\n".join([
                    f"  - {get_chinese_category(s['category'])}: ¥{s['actual']:.2f} / ¥{s['budget']:.2f} ({s['percentage']:.1f}%)"
                    for s in status_list
                ])
            else:
                result['message'] = "未设置预算。"
    
    else:
        result['message'] = "无法识别的查询类型"
    
    return result


def execute_sql_query(sql: str, params: tuple = ()) -> Dict[str, Any]:
    """
    执行 SQL 查询并返回结果
    
    Args:
        sql: SQL 查询语句
        params: 查询参数
        
    Returns:
        查询结果字典，包含 data 和 message
    """
    from db import query_db
    
    try:
        result = query_db(sql, params)
        
        # 将 Row 对象转换为字典
        result_list = [dict(row) for row in result]
        
        return {
            'data': result_list,
            'message': None
        }
    except Exception as e:
        return {
            'data': None,
            'message': f"查询执行失败: {e}"
        }
    
    return result


def format_response(query_result: Dict[str, Any]) -> str:
    """Format query result into natural language response."""
    return query_result.get('message', 'No result available')