#!/usr/bin/env python3
"""
测试时间范围选择功能
"""

import requests
import json

API_BASE_URL = "http://localhost:8000"

def test_custom_date_range():
    """测试自定义日期范围"""
    print("=== 测试自定义日期范围 ===")

    # 测试 1: 自定义日期范围 (2026-03-01 到 2026-03-15)
    print("\n测试 1: 自定义日期范围 (2026-03-01 到 2026-03-15)")
    response = requests.get(f"{API_BASE_URL}/api/stats/summary", params={
        "start_date": "2026-03-01",
        "end_date": "2026-03-15"
    })
    data = response.json()
    print(f"  总支出: ¥{data['total_expense']:.2f}")
    print(f"  交易笔数: {data['transaction_count']}")

    # 测试 2: 按月选择 (2026-03)
    print("\n测试 2: 按月选择 (2026-03)")
    response = requests.get(f"{API_BASE_URL}/api/stats/summary", params={
        "start_date": "2026-03-01",
        "end_date": "2026-03-31"
    })
    data = response.json()
    print(f"  总支出: ¥{data['total_expense']:.2f}")
    print(f"  交易笔数: {data['transaction_count']}")

    # 测试 3: 预设范围 (本月)
    print("\n测试 3: 预设范围 (本月)")
    response = requests.get(f"{API_BASE_URL}/api/stats/summary", params={
        "period": "month"
    })
    data = response.json()
    print(f"  总支出: ¥{data['total_expense']:.2f}")
    print(f"  交易笔数: {data['transaction_count']}")

    # 测试 4: 自定义日期范围 (仅开始日期)
    print("\n测试 4: 自定义日期范围 (仅开始日期: 2026-03-10)")
    response = requests.get(f"{API_BASE_URL}/api/stats/summary", params={
        "start_date": "2026-03-10"
    })
    data = response.json()
    print(f"  总支出: ¥{data['total_expense']:.2f}")
    print(f"  交易笔数: {data['transaction_count']}")

    # 测试 5: 自定义日期范围 (仅结束日期)
    print("\n测试 5: 自定义日期范围 (仅结束日期: 2026-03-15)")
    response = requests.get(f"{API_BASE_URL}/api/stats/summary", params={
        "end_date": "2026-03-15"
    })
    data = response.json()
    print(f"  总支出: ¥{data['total_expense']:.2f}")
    print(f"  交易笔数: {data['transaction_count']}")

    # 测试 6: 按类别统计 (自定义日期范围)
    print("\n测试 6: 按类别统计 (自定义日期范围: 2026-03-01 到 2026-03-15)")
    response = requests.get(f"{API_BASE_URL}/api/stats/by-category", params={
        "start_date": "2026-03-01",
        "end_date": "2026-03-15",
        "transaction_type": "expense"
    })
    data = response.json()
    print(f"  类别数量: {len(data)}")
    for category in data:
        print(f"    {category['category']}: ¥{category['amount']:.2f} ({category['percentage']:.1f}%)")

    # 测试 7: 预设范围 (今天)
    print("\n测试 7: 预设范围 (今天)")
    response = requests.get(f"{API_BASE_URL}/api/stats/summary", params={
        "period": "today"
    })
    data = response.json()
    print(f"  总支出: ¥{data['total_expense']:.2f}")
    print(f"  交易笔数: {data['transaction_count']}")

    # 测试 8: 预设范围 (全部)
    print("\n测试 8: 预设范围 (全部)")
    response = requests.get(f"{API_BASE_URL}/api/stats/summary", params={
        "period": "all"
    })
    data = response.json()
    print(f"  总支出: ¥{data['total_expense']:.2f}")
    print(f"  交易笔数: {data['transaction_count']}")

    print("\n=== 所有测试完成 ===")

if __name__ == "__main__":
    test_custom_date_range()