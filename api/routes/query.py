from fastapi import APIRouter, HTTPException

import sys
import os
import re

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from llm_parser import get_llm_parser
from query import execute_sql_query
from models import QueryRequest, QueryResponse, ApiResponse

router = APIRouter()


def validate_sql(sql: str) -> tuple[bool, str]:
    """
    验证 SQL 查询是否安全
    
    Args:
        sql: SQL 查询语句
    
    Returns:
        (是否安全, 错误信息)
    """
    # 检查是否只包含 SELECT 语句
    sql_upper = sql.upper().strip()
    
    # 禁止的关键字
    forbidden_keywords = [
        'DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'CREATE',
        'TRUNCATE', 'GRANT', 'REVOKE', 'COMMIT', 'ROLLBACK'
    ]
    
    for keyword in forbidden_keywords:
        if keyword in sql_upper:
            return False, f"禁止使用 {keyword} 语句"
    
    # 必须以 SELECT 开头
    if not sql_upper.startswith('SELECT'):
        return False, "只允许 SELECT 查询"
    
    # 检查是否有可疑的函数或命令
    dangerous_patterns = [
        r'\bexec\b',
        r'\bexecute\b',
        r'\bsp_executesql\b',
        r'\bxp_\w+',
        r'\bshell\b',
        r'\bsystem\b'
    ]
    
    for pattern in dangerous_patterns:
        if re.search(pattern, sql_upper, re.IGNORECASE):
            return False, f"检测到可疑模式: {pattern}"
    
    # 只允许查询特定的表
    allowed_tables = ['transactions', 'budgets']
    table_pattern = r'\bFROM\s+(\w+)'
    tables = re.findall(table_pattern, sql_upper, re.IGNORECASE)
    
    for table in tables:
        if table.lower() not in allowed_tables:
            return False, f"不允许查询表: {table}"
    
    return True, ""


@router.post("/", response_model=ApiResponse)
async def natural_language_query(query: QueryRequest):
    """自然语言查询"""
    try:
        llm_parser = get_llm_parser()
        if not llm_parser:
            raise HTTPException(status_code=503, detail="LLM 服务不可用")
        
        # 使用 LLM 生成 SQL 查询
        sql_query = llm_parser.generate_sql_query(query.question)
        if not sql_query:
            raise HTTPException(status_code=400, detail="无法解析查询")
        
        # 验证 SQL 是否安全
        sql = sql_query['sql']
        is_safe, error_msg = validate_sql(sql)
        if not is_safe:
            raise HTTPException(status_code=400, detail=f"查询不安全: {error_msg}")
        
        # 执行 SQL 查询
        result = execute_sql_query(sql, tuple(sql_query.get('params', [])))
        
        # 使用 LLM 格式化结果
        response = llm_parser.format_response(result, query.question)
        
        return ApiResponse(
            success=True,
            message=response,
            data={"result": result.get('data')}
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))