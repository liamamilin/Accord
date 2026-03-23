import sqlite3
from typing import List, Dict, Any, Optional
from contextlib import contextmanager
import os

# 获取项目根目录
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(PROJECT_DIR, 'data', 'accord.db')


@contextmanager
def get_db_connection():
    """Create and return a database connection with context manager."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    """Initialize the database with required tables."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                account TEXT,
                type TEXT NOT NULL,
                note TEXT
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                period TEXT NOT NULL
            )
        """)


def insert_transaction(date: str, amount: float, category: str, 
                      account: Optional[str], type: str, note: Optional[str]) -> int:
    """Insert a transaction into the database and return its ID."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO transactions (date, amount, category, account, type, note)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (date, amount, category, account, type, note))
        
        return cursor.lastrowid


def insert_budget(category: str, amount: float, period: str) -> int:
    """Insert a budget into the database and return its ID."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO budgets (category, amount, period)
            VALUES (?, ?, ?)
        """, (category, amount, period))
        
        return cursor.lastrowid


def update_budget(category: str, amount: float, period: str) -> bool:
    """
    更新预算
    
    Args:
        category: 类别
        amount: 新的预算金额
        period: 周期（monthly/yearly）
    
    Returns:
        是否更新成功
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE budgets
            SET amount = ?
            WHERE category = ? AND period = ?
        """, (amount, category, period))
        
        return cursor.rowcount > 0


def get_budgets() -> List[Dict[str, Any]]:
    """
    获取所有预算
    
    Returns:
        预算列表
    """
    return query_db("SELECT * FROM budgets ORDER BY category, period")


def get_budget(category: str, period: str) -> Optional[Dict[str, Any]]:
    """
    获取指定类别和周期的预算
    
    Args:
        category: 类别
        period: 周期
    
    Returns:
        预算信息，如果不存在返回 None
    """
    result = query_db(
        "SELECT * FROM budgets WHERE category = ? AND period = ?",
        (category, period)
    )
    return result[0] if result else None


def delete_budget(category: str, period: str) -> bool:
    """
    删除预算
    
    Args:
        category: 类别
        period: 周期
    
    Returns:
        是否删除成功
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            DELETE FROM budgets
            WHERE category = ? AND period = ?
        """, (category, period))
        
        return cursor.rowcount > 0


def query_db(query: str, params: tuple = ()) -> List[Dict[str, Any]]:
    """Execute a query and return results as a list of dictionaries."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute(query, params)
        results = [dict(row) for row in cursor.fetchall()]
        
        return results


def get_transactions(date: Optional[str] = None, category: Optional[str] = None, 
                    transaction_type: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    获取交易记录
    
    Args:
        date: 日期（YYYY-MM-DD），如果为 None 则查询所有日期
        category: 类别，如果为 None 则查询所有类别
        transaction_type: 类型（expense/income），如果为 None 则查询所有类型
    
    Returns:
        交易记录列表
    """
    query = "SELECT * FROM transactions WHERE 1=1"
    params = []
    
    if date:
        query += " AND date = ?"
        params.append(date)
    
    if category:
        query += " AND category = ?"
        params.append(category)
    
    if transaction_type:
        query += " AND type = ?"
        params.append(transaction_type)
    
    query += " ORDER BY date DESC, id DESC"
    
    return query_db(query, tuple(params))


def delete_transaction(transaction_id: int) -> bool:
    """
    删除交易记录
    
    Args:
        transaction_id: 交易 ID
    
    Returns:
        是否删除成功
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
        
        return cursor.rowcount > 0


def insert_transactions_batch(transactions: List[Dict[str, Any]]) -> List[int]:
    """
    批量插入交易记录，支持事务
    
    Args:
        transactions: 交易列表，每个交易是一个字典
    
    Returns:
        成功插入的交易 ID 列表
    
    Raises:
        Exception: 如果插入失败，所有已插入的数据会回滚
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        created_ids = []
        
        try:
            for txn in transactions:
                cursor.execute("""
                    INSERT INTO transactions (date, amount, category, account, type, note)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (txn['date'], txn['amount'], txn['category'], 
                      txn.get('account'), txn['type'], txn.get('note')))
                created_ids.append(cursor.lastrowid)
            
            return created_ids
        except Exception:
            # 连接管理器会自动回滚
            raise


def delete_transactions_batch(transaction_ids: List[int]) -> bool:
    """
    批量删除交易记录，支持事务
    
    Args:
        transaction_ids: 交易 ID 列表
    
    Returns:
        是否删除成功
    
    Raises:
        Exception: 如果删除失败，所有已删除的数据会回滚
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        try:
            placeholders = ','.join('?' * len(transaction_ids))
            cursor.execute(f"DELETE FROM transactions WHERE id IN ({placeholders})", tuple(transaction_ids))
            
            return cursor.rowcount > 0
        except Exception:
            # 连接管理器会自动回滚
            raise