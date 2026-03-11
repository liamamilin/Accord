from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ===== 交易相关模型 =====

class TransactionBase(BaseModel):
    date: str = Field(..., description="交易日期 (YYYY-MM-DD)")
    amount: float = Field(..., gt=0, description="交易金额")
    category: str = Field(..., description="交易类别")
    type: str = Field(..., pattern="^(expense|income)$", description="交易类型: expense 或 income")
    account: Optional[str] = Field(None, description="账户名称")
    note: Optional[str] = Field(None, description="备注")


class TransactionCreate(TransactionBase):
    pass


class TransactionUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0)
    category: Optional[str] = None
    type: Optional[str] = Field(None, pattern="^(expense|income)$")
    account: Optional[str] = None
    note: Optional[str] = None


class TransactionResponse(TransactionBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ===== 批量交易模型 =====

class BatchTransactionCreate(BaseModel):
    transactions: List[TransactionCreate]


# ===== 预算相关模型 =====

class BudgetBase(BaseModel):
    category: str = Field(..., description="预算类别")
    amount: float = Field(..., gt=0, description="预算金额")
    period: str = Field(..., pattern="^(monthly|yearly)$", description="预算周期: monthly 或 yearly")


class BudgetCreate(BudgetBase):
    pass


class BudgetUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0)
    period: Optional[str] = Field(None, pattern="^(monthly|yearly)$")


class BudgetResponse(BudgetBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ===== 预算状态模型 =====

class BudgetStatus(BaseModel):
    category: str
    budget_amount: float
    used_amount: float
    remaining_amount: float
    percentage: float
    period: str


# ===== 查询相关模型 =====

class QueryRequest(BaseModel):
    question: str = Field(..., description="自然语言查询问题")


class QueryResponse(BaseModel):
    message: str
    data: Optional[dict] = None


# ===== 统计相关模型 =====

class SummaryStats(BaseModel):
    total_expense: float
    total_income: float
    net_income: float
    transaction_count: int


class CategoryStats(BaseModel):
    category: str
    amount: float
    percentage: float
    count: int


# ===== 通用响应模型 =====

class ApiResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None