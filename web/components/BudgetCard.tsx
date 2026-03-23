'use client';

import { BudgetStatus } from '@/types';

interface BudgetCardProps {
  budget: BudgetStatus;
  onEdit?: (budget: BudgetStatus) => void;
  onDelete?: (category: string, period: string) => void;
}

export default function BudgetCard({ budget, onEdit, onDelete }: BudgetCardProps) {
  const categoryNames: Record<string, string> = {
    food: '食物',
    transport: '交通',
    entertainment: '娱乐',
    shopping: '购物',
    utilities: '水电',
    health: '医疗',
    education: '教育',
    salary: '工资',
    other: '其他',
  };

  const chineseCategory = categoryNames[budget.category] || budget.category;
  const percentage = Math.min(100, Math.max(0, budget.percentage));
  
  // 根据使用率确定颜色
  const getColor = () => {
    if (percentage >= 90) return 'bg-red-500';
    if (percentage >= 70) return 'bg-orange-500';
    if (percentage >= 50) return 'bg-yellow-500';
    return 'bg-green-500';
  };

  const isOverBudget = budget.remaining_amount < 0;

  const handleEdit = () => {
    onEdit?.(budget);
  };

  const handleDelete = () => {
    if (window.confirm(`确定要删除${chineseCategory}的${budget.period === 'monthly' ? '月度' : '年度'}预算吗？`)) {
      onDelete?.(budget.category, budget.period);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h3 className="text-lg font-semibold text-gray-800">{chineseCategory}</h3>
          <p className="text-sm text-gray-500">
            {budget.period === 'monthly' ? '月度预算' : '年度预算'}
          </p>
        </div>
        <div className="text-right">
          <p className={`text-2xl font-bold ${isOverBudget ? 'text-red-600' : 'text-gray-800'}`}>
            ¥{budget.remaining_amount.toFixed(2)}
          </p>
          <p className="text-sm text-gray-500">
            {isOverBudget ? '超支' : '剩余'}
          </p>
        </div>
      </div>

      {/* 进度条 */}
      <div className="mb-4">
        <div className="flex justify-between text-sm mb-1">
          <span className="text-gray-600">已用 ¥{budget.used_amount.toFixed(2)}</span>
          <span className="text-gray-600">预算 ¥{budget.budget_amount.toFixed(2)}</span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-3">
          <div
            className={`${getColor()} h-3 rounded-full transition-all duration-300`}
            style={{ width: `${percentage}%` }}
          />
        </div>
        <p className="text-right text-sm mt-1 text-gray-600">
          {percentage.toFixed(0)}%
        </p>
      </div>

      {/* 操作按钮 */}
      <div className="flex gap-2">
        <button 
          onClick={handleEdit}
          className="flex-1 px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 transition-colors text-sm"
        >
          编辑
        </button>
        <button 
          onClick={handleDelete}
          className="px-4 py-2 bg-red-500 text-white rounded-md hover:bg-red-600 transition-colors text-sm"
        >
          删除
        </button>
      </div>
    </div>
  );
}