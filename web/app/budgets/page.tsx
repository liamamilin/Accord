'use client';

import Link from 'next/link';
import { useEffect, useState } from 'react';
import { budgetsApi } from '@/lib/api';
import BudgetCard from '@/components/BudgetCard';
import BudgetDialog from '@/components/BudgetDialog';
import { BudgetStatus } from '@/types';

export default function BudgetsPage() {
  const [budgets, setBudgets] = useState<BudgetStatus[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isDialogOpen, setIsDialogOpen] = useState(false);
  const [editingBudget, setEditingBudget] = useState<BudgetStatus | null>(null);

  useEffect(() => {
    fetchBudgets();
  }, []);

  const fetchBudgets = async () => {
    try {
      setIsLoading(true);
      const data = await budgetsApi.getStatus('monthly');
      setBudgets(data);
    } catch (error) {
      console.error('获取预算失败:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSaveBudget = async (budget: any) => {
    try {
      if (editingBudget) {
        // 更新预算
        await budgetsApi.update(editingBudget.category, editingBudget.period, { amount: budget.amount });
      } else {
        // 创建预算
        await budgetsApi.create(budget);
      }
      fetchBudgets();
      setIsDialogOpen(false);
      setEditingBudget(null);
    } catch (error) {
      console.error('保存预算失败:', error);
    }
  };

  const handleEditBudget = (budget: BudgetStatus) => {
    setEditingBudget(budget);
    setIsDialogOpen(true);
  };

  const handleDeleteBudget = async (category: string, period: string) => {
    try {
      await budgetsApi.delete(category, period);
      fetchBudgets();
    } catch (error) {
      console.error('删除预算失败:', error);
    }
  };

  const handleCloseDialog = () => {
    setIsDialogOpen(false);
    setEditingBudget(null);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* 顶部导航 */}
      <nav className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center gap-4">
              <Link
                href="/"
                className="text-gray-500 hover:text-gray-700 transition-colors"
              >
                <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 19l-7-7m0 0l7-7m-7 7h18" />
                </svg>
              </Link>
              <h1 className="text-2xl font-bold text-gray-900">预算管理</h1>
            </div>
            <button
              onClick={() => setIsDialogOpen(true)}
              className="px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 transition-colors"
            >
              + 设置预算
            </button>
          </div>
        </div>
      </nav>

      {/* 主要内容 */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {isLoading ? (
          <div className="text-center py-12">
            <div className="inline-block h-8 w-8 animate-spin rounded-full border-4 border-solid border-current border-r-transparent align-[-0.125em] motion-reduce:animate-[spin_1.5s_linear_infinite]"></div>
            <p className="mt-4 text-gray-600">加载中...</p>
          </div>
        ) : budgets.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-600 text-lg">暂无预算</p>
            <p className="text-gray-500 mt-2">点击上方按钮开始设置您的预算</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {budgets.map((budget) => (
              <BudgetCard 
                key={`${budget.category}-${budget.period}`} 
                budget={budget}
                onEdit={handleEditBudget}
                onDelete={handleDeleteBudget}
              />
            ))}
          </div>
        )}
      </main>

      {/* 预算设置对话框 */}
      <BudgetDialog
        isOpen={isDialogOpen}
        onClose={handleCloseDialog}
        onSave={handleSaveBudget}
        initialData={editingBudget}
      />
    </div>
  );
}