from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from datetime import datetime, timedelta

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from db import query_db
from models import SummaryStats, CategoryStats, ApiResponse

router = APIRouter()


def get_date_filter(period: str) -> tuple[str, dict]:
    """获取日期过滤条件
    
    Args:
        period: 时间周期 (today/week/month/year/all)
    
    Returns:
        (SQL 过滤条件, 参数字典)
    """
    now = datetime.now()
    
    if period == "today":
        date_filter = "date = ?"
        params = (now.strftime('%Y-%m-%d'),)
    elif period == "week":
        # 本周（从周一算起）
        days_since_monday = now.weekday()
        monday = now - timedelta(days=days_since_monday)
        date_filter = "date >= ?"
        params = (monday.strftime('%Y-%m-%d'),)
    elif period == "month":
        date_filter = "strftime('%Y-%m', date) = ?"
        params = (now.strftime('%Y-%m'),)
    elif period == "year":
        date_filter = "strftime('%Y', date) = ?"
        params = (now.strftime('%Y'),)
    else:  # all
        date_filter = "1=1"
        params = ()
    
    return date_filter, params


@router.get("/summary", response_model=SummaryStats)
async def get_summary(
    period: str = Query("month", description="时间周期: today/week/month/year/all")
):
    """获取概览统计"""
    try:
        date_filter, params = get_date_filter(period)
        
        # 总支出
        expense_result = query_db(
            f"SELECT SUM(amount) as total FROM transactions WHERE type = 'expense' AND {date_filter}",
            params
        )
        total_expense = expense_result[0]['total'] if expense_result and expense_result[0]['total'] else 0.0
        
        # 总收入
        income_result = query_db(
            f"SELECT SUM(amount) as total FROM transactions WHERE type = 'income' AND {date_filter}",
            params
        )
        total_income = income_result[0]['total'] if income_result and income_result[0]['total'] else 0.0
        
        # 交易笔数
        count_result = query_db(
            f"SELECT COUNT(*) as total FROM transactions WHERE {date_filter}",
            params
        )
        transaction_count = count_result[0]['total'] if count_result else 0
        
        return SummaryStats(
            total_expense=total_expense,
            total_income=total_income,
            net_income=total_income - total_expense,
            transaction_count=transaction_count
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/by-category", response_model=list[CategoryStats])
async def get_stats_by_category(
    period: str = Query("month", description="时间周期: today/week/month/year/all"),
    transaction_type: str = Query("expense", description="交易类型: expense/income")
):
    """按类别统计"""
    try:
        date_filter, params = get_date_filter(period)
        
        # 按类别统计
        results = query_db(
            f"""SELECT category, SUM(amount) as amount, COUNT(*) as count
               FROM transactions 
               WHERE type = ? AND {date_filter}
               GROUP BY category
               ORDER BY amount DESC""",
            (transaction_type,) + params
        )
        
        # 计算总金额
        total_amount = sum(r['amount'] for r in results) if results else 0.0
        
        # 构建响应
        stats = []
        for result in results:
            percentage = (result['amount'] / total_amount * 100) if total_amount > 0 else 0
            stats.append(CategoryStats(
                category=result['category'],
                amount=result['amount'],
                percentage=percentage,
                count=result['count']
            ))
        
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/trends")
async def get_trends(
    period: str = Query("month", description="时间周期: today/week/month/year/all"),
    days: int = Query(30, description="天数")
):
    """获取趋势数据"""
    try:
        now = datetime.now()
        
        # 获取最近 N 天的数据
        results = query_db(
            """SELECT date, type, SUM(amount) as amount
               FROM transactions
               WHERE date >= date('now', ?)
               GROUP BY date, type
               ORDER BY date ASC""",
            (f"-{days} days",)
        )
        
        # 构建响应
        trends = {}
        for result in results:
            date_str = result['date']
            if date_str not in trends:
                trends[date_str] = {"date": date_str, "expense": 0.0, "income": 0.0}
            trends[date_str][result['type']] = result['amount']
        
        return ApiResponse(
            success=True,
            message="趋势数据获取成功",
            data={"trends": list(trends.values())}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))