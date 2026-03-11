from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from db import (
    insert_budget,
    get_budgets,
    get_budget,
    update_budget,
    delete_budget,
    query_db
)
from models import (
    BudgetCreate,
    BudgetUpdate,
    BudgetResponse,
    BudgetStatus,
    ApiResponse
)

router = APIRouter()


@router.get("/", response_model=List[BudgetResponse])
async def list_budgets(
    period: Optional[str] = Query(None, description="预算周期 (monthly/yearly)")
):
    """获取预算列表"""
    try:
        budgets = get_budgets()
        if period:
            budgets = [b for b in budgets if b['period'] == period]
        return [BudgetResponse(**b) for b in budgets]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/status", response_model=List[BudgetStatus])
async def get_budget_status(
    period: str = Query("monthly", description="预算周期 (monthly/yearly)")
):
    """获取预算状态（包含已用金额和剩余金额）"""
    try:
        budgets = get_budgets()
        now = datetime.now()
        
        statuses = []
        for budget in budgets:
            if budget['period'] != period:
                continue
            
            # 计算本月的已用金额
            if period == 'monthly':
                month_str = now.strftime('%Y-%m')
                used_result = query_db(
                    """SELECT SUM(amount) as total 
                       FROM transactions 
                       WHERE type = 'expense' 
                       AND category = ?
                       AND strftime('%Y-%m', date) = ?""",
                    (budget['category'], month_str)
                )
            else:
                year_str = now.strftime('%Y')
                used_result = query_db(
                    """SELECT SUM(amount) as total 
                       FROM transactions 
                       WHERE type = 'expense' 
                       AND category = ?
                       AND strftime('%Y', date) = ?""",
                    (budget['category'], year_str)
                )
            
            used_amount = used_result[0]['total'] if used_result and used_result[0]['total'] else 0.0
            remaining_amount = budget['amount'] - used_amount
            percentage = (used_amount / budget['amount']) * 100 if budget['amount'] > 0 else 0
            
            statuses.append(BudgetStatus(
                category=budget['category'],
                budget_amount=budget['amount'],
                used_amount=used_amount,
                remaining_amount=remaining_amount,
                percentage=percentage,
                period=budget['period']
            ))
        
        return statuses
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{category}/{period}", response_model=BudgetResponse)
async def get_budget_endpoint(category: str, period: str):
    """获取指定预算"""
    try:
        budget = get_budget(category, period)
        if budget:
            return BudgetResponse(**budget)
        else:
            raise HTTPException(status_code=404, detail="预算不存在")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=ApiResponse)
async def create_budget(budget: BudgetCreate):
    """设置预算"""
    try:
        # 检查是否已存在
        existing = get_budget(budget.category, budget.period)
        if existing:
            raise HTTPException(
                status_code=400, 
                detail=f"类别 {budget.category} 的 {budget.period} 预算已存在，请使用 PUT 更新"
            )
        
        budget_id = insert_budget(
            category=budget.category,
            amount=budget.amount,
            period=budget.period
        )
        return ApiResponse(
            success=True,
            message=f"预算已设置（ID: {budget_id}）",
            data={"id": budget_id}
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{category}/{period}", response_model=ApiResponse)
async def update_budget_endpoint(category: str, period: str, budget: BudgetUpdate):
    """更新预算"""
    try:
        success = update_budget(
            category=category,
            amount=budget.amount,
            period=period
        )
        if success:
            return ApiResponse(
                success=True,
                message="预算已更新"
            )
        else:
            raise HTTPException(status_code=404, detail="预算不存在")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{category}/{period}", response_model=ApiResponse)
async def delete_budget_endpoint(category: str, period: str):
    """删除预算"""
    try:
        success = delete_budget(category, period)
        if success:
            return ApiResponse(
                success=True,
                message="预算已删除"
            )
        else:
            raise HTTPException(status_code=404, detail="预算不存在")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))