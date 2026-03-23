import json
import requests
from typing import Dict, Optional, Any


class OllamaParser:
    """使用 Ollama 本地大模型进行自然语言解析"""
    
    def __init__(self, model: str = "gemma3:12b", base_url: str = "http://localhost:11434"):
        """
        初始化 Ollama 解析器
        
        Args:
            model: 使用的模型名称，默认 gemma3:12b
            base_url: Ollama 服务地址，默认 http://localhost:11434
        """
        self.model = model
        self.base_url = base_url
        self.api_url = f"{base_url}/api/generate"
    
    def _call_ollama(self, prompt: str) -> Optional[str]:
        """
        调用 Ollama API
        
        Args:
            prompt: 提示词
            
        Returns:
            模型响应文本，如果失败返回 None
        """
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "format": "json"
            }
            
            response = requests.post(self.api_url, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return result.get("response")
        except requests.exceptions.RequestException as e:
            print(f"⚠️  无法连接到 Ollama 服务: {e}")
            print(f"   请确保 Ollama 已启动: ollama serve")
            return None
        except Exception as e:
            print(f"⚠️  Ollama 解析出错: {e}")
            return None
    
    def parse_transaction(self, natural_language: str) -> Optional[Dict[str, Any]]:
        """
        使用 LLM 解析自然语言交易
        
        Args:
            natural_language: 自然语言输入
            
        Returns:
            解析后的交易数据字典，包含 amount, category, type, note, account
        """
        prompt = f"""你是一个财务交易解析助手。请分析以下自然语言，提取交易信息。

输入: "{natural_language}"

请返回 JSON 格式，包含以下字段：
- amount: 金额（数字）
- category: 类别（只能是: food, transport, entertainment, shopping, utilities, health, education, salary, other 之一）
- type: 类型（只能是: expense 或 income）
- note: 备注（原始输入）
- account: 账户（可选，如果没有则为 null）

只返回 JSON，不要有其他文字。"""

        response = self._call_ollama(prompt)
        
        if response is None:
            return None
        
        try:
            # 尝试解析 JSON 响应
            result = json.loads(response)
            
            # 验证必要字段
            if 'amount' not in result or 'category' not in result or 'type' not in result:
                print("⚠️  LLM 解析结果缺少必要字段")
                return None
            
            # 验证类型
            if result['type'] not in ['expense', 'income']:
                result['type'] = 'expense'
            
            if result['category'] not in ['food', 'transport', 'entertainment', 'shopping', 
                                           'utilities', 'health', 'education', 'salary', 'other']:
                result['category'] = 'other'
            
            return result
        except json.JSONDecodeError as e:
            print(f"⚠️  无法解析 LLM 响应: {e}")
            return None
    
    def parse_transactions(self, natural_language: str) -> Optional[list]:
        """
        使用 LLM 解析多条自然语言交易
        
        Args:
            natural_language: 包含多条交易的自然语言输入
            
        Returns:
            解析后的交易数据列表，每条包含 amount, category, type, note, account
        """
        prompt = f"""请从以下文本中提取所有交易记录：

"{natural_language}"

要求：
1. 识别文本中的每一笔交易
2. 每笔交易提取：金额、类别、类型、备注
3. 类别只能是：food, transport, entertainment, shopping, utilities, health, education, salary, other
4. 类型只能是：expense 或 income
5. 必须返回 JSON 数组格式

返回格式（JSON数组）：
[
  {{"amount": 数字, "category": "类别", "type": "类型", "note": "备注", "account": null}},
  {{"amount": 数字, "category": "类别", "type": "类型", "note": "备注", "account": null}}
]

只返回JSON数组，不要任何其他文字。"""

        response = self._call_ollama(prompt)
        
        if response is None:
            return None
        
        try:
            # 尝试解析 JSON 响应
            result = json.loads(response)
            
            # 处理 {"transactions": [...]} 格式
            if isinstance(result, dict) and 'transactions' in result:
                result = result['transactions']
            
            # 处理单个对象的情况（当只有一条交易时）
            if isinstance(result, dict) and 'amount' in result:
                result = [result]

            # 验证是否为数组
            if not isinstance(result, list):
                print("⚠️  LLM 解析结果应该是数组")
                return None
            
            # 验证并标准化每条交易
            valid_transactions = []
            for transaction in result:
                if 'amount' not in transaction or 'category' not in transaction or 'type' not in transaction:
                    continue
                
                # 添加默认字段
                if 'note' not in transaction:
                    transaction['note'] = natural_language
                if 'account' not in transaction:
                    transaction['account'] = None
                
                # 验证类型
                if transaction['type'] not in ['expense', 'income']:
                    transaction['type'] = 'expense'
                
                if transaction['category'] not in ['food', 'transport', 'entertainment', 'shopping', 
                                                    'utilities', 'health', 'education', 'salary', 'other']:
                    transaction['category'] = 'other'
                
                valid_transactions.append(transaction)
            
            return valid_transactions if valid_transactions else None
        except json.JSONDecodeError as e:
            print(f"⚠️  无法解析 LLM 响应: {e}")
            return None
    
    def parse_query(self, natural_language: str) -> Optional[Dict[str, Any]]:
        """
        使用 LLM 解析自然语言查询（已弃用，改用 generate_sql_query）
        
        Args:
            natural_language: 自然语言查询
            
        Returns:
            解析后的查询参数字典
        """
        # 直接调用新的 SQL 生成方法
        return self.generate_sql_query(natural_language)
    
    def generate_sql_query(self, natural_language: str) -> Optional[Dict[str, Any]]:
        """
        使用 LLM 生成 SQL 查询
        
        Args:
            natural_language: 自然语言查询
            
        Returns:
            包含 SQL 查询和参数的字典
        """
        from datetime import datetime
        
        current_date = datetime.now().strftime('%Y-%m-%d')
        current_month = datetime.now().month
        current_year = datetime.now().year
        
        prompt = f"""你是一个财务数据查询助手。请将自然语言问题转换为 SQLite SQL 查询。

当前日期: {current_date}
当前月份: {current_month}
当前年份: {current_year}

数据库表结构：

transactions 表:
- id: 主键
- date: 日期 (YYYY-MM-DD)
- amount: 金额
- category: 类别
- type: 类型 (expense/income)
- note: 备注
- account: 账户

budgets 表:
- id: 主键
- category: 类别
- amount: 预算金额
- period: 周期

请根据用户的问题生成 SQL 查询。

用户问题: "{natural_language}"

请返回 JSON 格式，包含以下字段：
- sql: SQL 查询语句
- params: 参数数组（用于参数化查询，防止 SQL 注入）
- query_type: 查询类型（spending/remaining_budget/category_spending/general）

示例:
用户问题: "这个月我花了多少钱？"
输出: {{"sql": "SELECT SUM(amount) as total FROM transactions WHERE type = 'expense' AND strftime('%Y-%m', date) = strftime('%Y-%m', '2026-03-03')", "params": [], "query_type": "spending"}}

用户问题: "食物花了多少钱？"
输出: {{"sql": "SELECT SUM(amount) as total, category FROM transactions WHERE type = 'expense' AND category = ?", "params": ["food"], "query_type": "category_spending"}}

用户问题: "这个月还有多少食物预算？"
输出: {{"sql": "SELECT b.amount - COALESCE(SUM(t.amount), 0) as remaining FROM budgets b LEFT JOIN transactions t ON b.category = t.category AND t.type = 'expense' AND strftime('%Y-%m', t.date) = strftime('%Y-%m', '2026-03-03') WHERE b.category = ? AND b.period = 'monthly'", "params": ["food"], "query_type": "remaining_budget"}}

用户问题: "食物预算还剩多少？"
输出: {{"sql": "SELECT b.amount - COALESCE(SUM(t.amount), 0) as remaining FROM budgets b LEFT JOIN transactions t ON b.category = t.category AND t.type = 'expense' AND strftime('%Y-%m', t.date) = strftime('%Y-%m', '2026-03-03') WHERE b.category = ? AND b.period = 'monthly'", "params": ["food"], "query_type": "remaining_budget"}}

用户问题: "食物预算是多少？"
输出: {{"sql": "SELECT amount as total FROM budgets WHERE category = ? AND period = 'monthly'", "params": ["food"], "query_type": "budget_amount"}}

重要提示：
1. 对于"还剩多少"、"还有多少"等预算相关问题，使用 remaining_budget 查询类型
2. 确保日期过滤使用 strftime('%Y-%m', date) 来匹配月份
3. 使用 COALESCE 处理 NULL 值

只返回 JSON，不要有其他文字。"""

        response = self._call_ollama(prompt)
        
        if response is None:
            return None
        
        try:
            result = json.loads(response)
            
            # 验证必要字段
            if 'sql' not in result:
                print("⚠️  LLM 生成的查询缺少 SQL 语句")
                return None
            
            # 确保 params 字段存在
            if 'params' not in result:
                result['params'] = []
            
            # 设置默认查询类型
            if 'query_type' not in result:
                result['query_type'] = 'general'
            
            return result
        except json.JSONDecodeError as e:
            print(f"⚠️  无法解析 LLM 响应: {e}")
            return None
    
    def format_query_result(self, natural_language: str, query_result: list, query_type: str) -> str:
        """
        使用 LLM 格式化查询结果，生成友好的自然语言回复
        
        Args:
            natural_language: 用户的原始问题
            query_result: SQL 查询结果（字典列表）
            query_type: 查询类型
            
        Returns:
            格式化后的自然语言回复
        """
        # 如果查询结果为空
        if not query_result:
            return "没有找到相关数据。"
        
        # 将查询结果转换为 JSON 字符串
        result_json = json.dumps(query_result, ensure_ascii=False, indent=2)
        
        prompt = f"""你是一个财务数据展示助手。请将查询结果转换为友好的中文回复。

用户问题: "{natural_language}"

查询结果（JSON格式）:
{result_json}

查询类型: {query_type}

要求:
1. 用清晰、友好的中文回答
2. 金额格式化为人民币格式（如：¥123.45）
3. 如果有多个结果，总结关键信息
4. 直接给出答案，不要有多余的解释

只返回回复内容，不要有其他文字。"""

        response = self._call_ollama(prompt)
        
        if response is None:
            # 如果 LLM 调用失败，使用简单的默认格式
            return self._simple_format_result(query_result, query_type)
        
        # 清理响应中的 JSON 标记
        response = response.strip()
        if response.startswith('```json'):
            response = response[7:]
        if response.startswith('```'):
            response = response[3:]
        if response.endswith('```'):
            response = response[:-3]
        response = response.strip()
        
        try:
            # 尝试解析为 JSON
            parsed = json.loads(response)
            if isinstance(parsed, dict) and 'answer' in parsed:
                return parsed['answer']
            elif isinstance(parsed, str):
                return parsed
            else:
                return response
        except json.JSONDecodeError:
            # 如果不是 JSON，直接返回
            return response
    
    def _simple_format_result(self, query_result: list, query_type: str) -> str:
        """
        简单格式化查询结果（备用方案）
        
        Args:
            query_result: 查询结果
            query_type: 查询类型
            
        Returns:
            格式化后的字符串
        """
        if not query_result:
            return "没有找到相关数据。"
        
        # 处理单行结果
        if len(query_result) == 1:
            row = query_result[0]
            if 'total' in row:
                total = row['total'] or 0
                return f"总计: ¥{total:.2f}"
            elif 'remaining' in row:
                remaining = row['remaining'] or 0
                if remaining > 0:
                    return f"剩余预算: ¥{remaining:.2f}"
                else:
                    return f"预算已超支: ¥{abs(remaining):.2f}"
            else:
                # 返回所有字段
                items = [f"{k}: {v}" for k, v in row.items()]
                return ", ".join(items)
        
        # 处理多行结果
        return f"找到 {len(query_result)} 条记录"
    
    def format_response(self, query_result: Dict[str, Any], question: str = "") -> str:
        """
        格式化查询响应，生成友好的自然语言回复
        
        Args:
            query_result: 查询结果字典
            question: 用户的问题（可选）
            
        Returns:
            格式化后的自然语言回复
        """
        def extract_json_value(message):
            """从 JSON 消息中提取主要值"""
            if message.startswith('{') and message.endswith('}'):
                try:
                    parsed = json.loads(message)
                    if isinstance(parsed, dict):
                        if 'total' in parsed:
                            return f"总计: {parsed['total']}"
                        elif 'remaining' in parsed:
                            remaining = parsed['remaining']
                            try:
                                remaining_val = float(remaining)
                                if remaining_val >= 0:
                                    return f"剩余预算: ¥{remaining_val:.2f}"
                                else:
                                    return f"预算已超支: ¥{abs(remaining_val):.2f}"
                            except (ValueError, TypeError):
                                return f"剩余: {remaining}"
                        elif 'answer' in parsed:
                            return parsed['answer']
                        else:
                            # 尝试提取第一个值
                            values = list(parsed.values())
                            if values and len(values) == 1:
                                return str(values[0])
                except json.JSONDecodeError:
                    pass
            return None
        
        # 如果有预格式化的消息，直接返回
        if 'message' in query_result and query_result['message']:
            message = query_result['message']
            extracted = extract_json_value(message)
            if extracted:
                return extracted
            return message
        
        # 如果有数据，尝试用 LLM 格式化
        if 'data' in query_result and query_result['data'] is not None:
            data = query_result['data']
            query_type = query_result.get('type', 'general')
            
            # 如果数据是列表，用新方法格式化
            if isinstance(data, list):
                formatted = self.format_query_result(question, data, query_type)
                # 后处理：如果返回的是 JSON 格式，尝试提取
                extracted = extract_json_value(formatted)
                if extracted:
                    return extracted
                return formatted
            else:
                # 如果是字典，转换为列表
                return self.format_query_result(question, [data], query_type)
        
        # 默认返回
        return '查询成功'


# 全局实例
_llm_parser = None
_llm_lock = None


def _get_llm_lock():
    """获取线程锁（懒加载）"""
    global _llm_lock
    if _llm_lock is None:
        import threading
        _llm_lock = threading.Lock()
    return _llm_lock


def get_llm_parser() -> Optional[OllamaParser]:
    """
    获取 LLM 解析器实例（线程安全单例模式）
    
    Returns:
        OllamaParser 实例，如果初始化失败返回 None
    """
    global _llm_parser
    
    if _llm_parser is None:
        lock = _get_llm_lock()
        with lock:
            # 双重检查锁定模式
            if _llm_parser is None:
                try:
                    _llm_parser = OllamaParser()
                except Exception as e:
                    print(f"⚠️  无法初始化 LLM 解析器: {e}")
                    return None
    
    return _llm_parser