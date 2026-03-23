from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from db import (
    insert_transaction, 
    insert_transactions_batch,
    get_transactions, 
    delete_transaction,
    delete_transactions_batch,
    query_db
)
from models import (
    TransactionCreate, 
    TransactionResponse,
    BatchTransactionCreate,
    ApiResponse
)

router = APIRouter()


@router.get("/", response_model=List[TransactionResponse])
async def list_transactions(
    date: Optional[str] = Query(None, description="交易日期 (YYYY-MM-DD)"),
    category: Optional[str] = Query(None, description="交易类别"),
    transaction_type: Optional[str] = Query(None, alias="type", description="交易类型 (expense/income)")
):
    """获取交易列表"""
    try:
        transactions = get_transactions(
            date=date,
            category=category,
            transaction_type=transaction_type
        )
        return [TransactionResponse(**t) for t in transactions]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=ApiResponse)
async def create_transaction(transaction: TransactionCreate):
    """添加交易"""
    try:
        transaction_id = insert_transaction(
            date=transaction.date,
            amount=transaction.amount,
            category=transaction.category,
            account=transaction.account,
            type=transaction.type,
            note=transaction.note
        )
        return ApiResponse(
            success=True,
            message=f"交易已添加（ID: {transaction_id}）",
            data={"id": transaction_id}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/batch", response_model=ApiResponse)
async def create_transactions_batch(batch: BatchTransactionCreate):
    """批量添加交易（支持事务）"""
    try:
        # 转换为字典列表
        transactions_data = [
            {
                'date': t.date,
                'amount': t.amount,
                'category': t.category,
                'account': t.account,
                'type': t.type,
                'note': t.note
            }
            for t in batch.transactions
        ]
        
        # 使用事务批量插入
        created_ids = insert_transactions_batch(transactions_data)
        
        return ApiResponse(
            success=True,
            message=f"成功添加 {len(created_ids)} 条交易",
            data={"ids": created_ids}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"批量添加交易失败: {str(e)}")


@router.delete("/{transaction_id}", response_model=ApiResponse)
async def delete_transaction_endpoint(transaction_id: int):
    """删除交易"""
    try:
        success = delete_transaction(transaction_id)
        if success:
            return ApiResponse(
                success=True,
                message=f"交易 {transaction_id} 已删除"
            )
        else:
            raise HTTPException(status_code=404, detail=f"交易 {transaction_id} 不存在")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))