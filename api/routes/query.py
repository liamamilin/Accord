from fastapi import APIRouter, HTTPException

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from llm_parser import get_llm_parser
from query import execute_sql_query
from models import QueryRequest, QueryResponse, ApiResponse

router = APIRouter()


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
        
        # 执行 SQL 查询
        result = execute_sql_query(sql_query['sql'], tuple(sql_query.get('params', [])))
        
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