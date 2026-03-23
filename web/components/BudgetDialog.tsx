'use client';

import { useState, useEffect } from 'react';
import { BudgetStatus } from '@/types';

interface BudgetDialogProps {
  isOpen: boolean;
  onClose: () => void;
  onSave: (budget: any) => void;
  initialData?: BudgetStatus | null;
}

export default function BudgetDialog({ isOpen, onClose, onSave, initialData }: BudgetDialogProps) {
  const [category, setCategory] = useState('food');
  const [amount, setAmount] = useState('');
  const [period, setPeriod] = useState('monthly');

  useEffect(() => {
    if (initialData) {
      setCategory(initialData.category);
      setAmount(initialData.budget_amount.toString());
      setPeriod(initialData.period);
    } else {
      setCategory('food');
      setAmount('');
      setPeriod('monthly');
    }
  }, [initialData, isOpen]);

  const categories = [
    { value: 'food', label: '食物' },
    { value: 'transport', label: '交通' },
    { value: 'entertainment', label: '娱乐' },
    { value: 'shopping', label: '购物' },
    { value: 'utilities', label: '水电' },
    { value: 'health', label: '医疗' },
    { value: 'education', label: '教育' },
    { value: 'other', label: '其他' },
  ];

  const periods = [
    { value: 'monthly', label: '月度' },
    { value: 'yearly', label: '年度' },
  ];

  if (!isOpen) return null;

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!amount) return;

    onSave({
      category,
      amount: parseFloat(amount),
      period,
    });

    // 重置表单
    setAmount('');
    onClose();
  };

  const handleClose = () => {
    // 重置表单
    setAmount('');
    onClose();
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg shadow-xl p-6 w-full max-w-md">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">
          {initialData ? '编辑预算' : '设置预算'}
        </h2>
        
        <form onSubmit={handleSubmit}>
          {/* 类别选择 */}
          <div className="mb-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              类别
            </label>
            <select
              value={category}
              onChange={(e) => setCategory(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-md text-gray-900 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              {categories.map((cat) => (
                <option key={cat.value} value={cat.value}>
                  {cat.label}
                </option>
              ))}
            </select>
          </div>

          {/* 金额输入 */}
          <div className="mb-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              预算金额
            </label>
            <input
              type="number"
              value={amount}
              onChange={(e) => setAmount(e.target.value)}
              placeholder="输入预算金额"
              step="0.01"
              min="0"
              className="w-full px-4 py-2 border border-gray-300 rounded-md text-gray-900 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          {/* 周期选择 */}
          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              周期
            </label>
            <select
              value={period}
              onChange={(e) => setPeriod(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-md text-gray-900 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              {periods.map((p) => (
                <option key={p.value} value={p.value}>
                  {p.label}
                </option>
              ))}
            </select>
          </div>

          {/* 按钮 */}
          <div className="flex gap-3">
            <button
              type="button"
              onClick={handleClose}
              className="flex-1 px-4 py-2 bg-gray-200 text-gray-800 rounded-md hover:bg-gray-300 transition-colors"
            >
              取消
            </button>
            <button
              type="submit"
              className="flex-1 px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 transition-colors"
            >
              保存
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}