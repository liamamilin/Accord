#!/usr/bin/env python3
"""测试预算管理功能"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from db import insert_budget, update_budget, get_budget, get_budgets, delete_budget

print("=== 测试预算管理功能 ===\n")

# 1. 设置预算
print("1. 设置预算")
budget_id = insert_budget('food', 500, 'monthly')
print(f"✓ 预算已设置（ID: {budget_id}）")

# 2. 获取预算
print("\n2. 获取预算")
budget = get_budget('food', 'monthly')
if budget:
    print(f"✓ 找到预算: {budget}")
else:
    print("✗ 未找到预算")

# 3. 更新预算
print("\n3. 更新预算")
if update_budget('food', 600, 'monthly'):
    print("✓ 预算已更新")
else:
    print("✗ 预算更新失败")

# 4. 验证更新
print("\n4. 验证更新")
updated_budget = get_budget('food', 'monthly')
if updated_budget:
    print(f"✓ 更新后的预算: {updated_budget}")

# 5. 列出所有预算
print("\n5. 列出所有预算")
budgets = get_budgets()
for b in budgets:
    print(f"  - {b}")

# 6. 删除预算
print("\n6. 删除预算")
if delete_budget('food', 'monthly'):
    print("✓ 预算已删除")
else:
    print("✗ 预算删除失败")

print("\n=== 测试完成 ===")