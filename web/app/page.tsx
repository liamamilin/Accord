'use client';

import Link from 'next/link';
import { useEffect, useState } from 'react';
import { budgetsApi, statsApi, transactionsApi } from '@/lib/api';
import { BudgetStatus, SummaryStats, CategoryStats } from '@/types';
import TransactionDialog from '@/components/TransactionDialog';
import DateRangePicker from '@/components/DateRangePicker';

type DateMode = 'period' | 'date' | 'month';
type TimeRange = 'today' | 'week' | 'month' | 'year' | 'all';

export default function HomePage() {
  const [stats, setStats] = useState<SummaryStats | null>(null);
  const [budgets, setBudgets] = useState<BudgetStatus[]>([]);
  const [categoryStats, setCategoryStats] = useState<CategoryStats[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isTransactionDialogOpen, setIsTransactionDialogOpen] = useState(false);
  const [isStatsDialogOpen, setIsStatsDialogOpen] = useState(false);
  const [dateRange, setDateRange] = useState<{
    mode: DateMode;
    period?: TimeRange;
    date?: string;
    startDate?: string;
    endDate?: string;
    month?: string;
  }>({
    mode: 'period',
    period: 'month',
  });
  const [timeRangeLabel, setTimeRangeLabel] = useState<string>('本月');

  useEffect(() => {
    fetchData();
  }, [dateRange]);

  const fetchData = async () => {
    try {
      setIsLoading(true);
      
      // 根据不同的模式构建 API 参数
      let params: any = {};
      let newLabel = '';

      if (dateRange.mode === 'period') {
        params.period = dateRange.period;
        const labels: Record<TimeRange, string> = {
          today: '今天',
          week: '本周',
          month: '本月',
          year: '今年',
          all: '全部',
        };
        newLabel = labels[dateRange.period as TimeRange] || '';
      } else if (dateRange.mode === 'date') {
        params.start_date = dateRange.startDate;
        params.end_date = dateRange.endDate;
        newLabel = `${dateRange.startDate} 至 ${dateRange.endDate}`;
      } else if (dateRange.mode === 'month') {
        params.start_date = `${dateRange.month}-01`;
        // 获取该月的最后一天
        const [year, month] = dateRange.month!.split('-');
        const lastDay = new Date(parseInt(year), parseInt(month), 0).getDate();
        params.end_date = `${dateRange.month}-${lastDay}`;
        newLabel = `${dateRange.month}月`;
      }

      setTimeRangeLabel(newLabel);

      const [statsData, budgetsData, categoryStatsData] = await Promise.all([
        statsApi.summary(params),
        budgetsApi.getStatus('monthly'),
        statsApi.byCategory(params),
      ]);
      setStats(statsData);
      setBudgets(budgetsData);
      setCategoryStats(categoryStatsData);
    } catch (error) {
      console.error('获取数据失败:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSaveTransaction = async (transaction: any) => {
    try {
      await transactionsApi.create(transaction);
      fetchData();
    } catch (error) {
      console.error('添加交易失败:', error);
    }
  };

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

  const totalBudget = budgets.reduce((sum, b) => sum + b.budget_amount, 0);
  const totalUsed = budgets.reduce((sum, b) => sum + b.used_amount, 0);
  const totalRemaining = totalBudget - totalUsed;
  const totalPercentage = totalBudget > 0 ? (totalUsed / totalBudget) * 100 : 0;

  return (
    <div className="min-h-screen bg-gray-50">
      {/* 顶部导航 */}
      <nav className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <h1 className="text-2xl font-bold text-gray-900">Accord</h1>
            <div className="flex gap-4">
              <Link
                href="/budgets"
                className="px-4 py-2 text-blue-500 hover:text-blue-600 font-medium"
              >
                预算管理
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* 主要内容 */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* 时间范围选择器 */}
        <DateRangePicker
          value={dateRange}
          onChange={setDateRange}
        />

        {isLoading ? (
          <div className="text-center py-12">
            <div className="inline-block h-8 w-8 animate-spin rounded-full border-4 border-solid border-current border-r-transparent align-[-0.125em] motion-reduce:animate-[spin_1.5s_linear_infinite]"></div>
            <p className="mt-4 text-gray-600">加载中...</p>
          </div>
        ) : (
          <>
            {/* 统计卡片 */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
              <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
                <p className="text-sm text-gray-500 mb-2">总支出</p>
                <p className="text-3xl font-bold text-gray-800">
                  ¥{stats?.total_expense.toFixed(2) || 0}
                </p>
              </div>
              <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
                <p className="text-sm text-gray-500 mb-2">总收入</p>
                <p className="text-3xl font-bold text-green-600">
                  ¥{stats?.total_income.toFixed(2) || 0}
                </p>
              </div>
              <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
                <p className="text-sm text-gray-500 mb-2">净收入</p>
                <p className={`text-3xl font-bold ${stats?.net_income >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                  ¥{stats?.net_income.toFixed(2) || 0}
                </p>
              </div>
              <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
                <p className="text-sm text-gray-500 mb-2">交易笔数</p>
                <p className="text-3xl font-bold text-gray-800">
                  {stats?.transaction_count || 0}
                </p>
              </div>
            </div>

            {/* 预算概览 */}
            <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200 mb-8">
              <h2 className="text-xl font-bold text-gray-800 mb-4">💰 预算概览（本月）</h2>
              
              <div className="mb-6">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-gray-600">总预算</span>
                  <span className="text-2xl font-bold text-gray-800">
                    ¥{totalBudget.toFixed(2)}
                  </span>
                </div>
                <div className="flex justify-between items-center mb-2">
                  <span className="text-gray-600">已用</span>
                  <span className="text-2xl font-bold text-orange-600">
                    ¥{totalUsed.toFixed(2)}
                  </span>
                </div>
                <div className="flex justify-between items-center mb-4">
                  <span className="text-gray-600">剩余</span>
                  <span className={`text-2xl font-bold ${totalRemaining >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                    ¥{totalRemaining.toFixed(2)}
                  </span>
                </div>
                
                {/* 总预算进度条 */}
                <div className="w-full bg-gray-200 rounded-full h-4">
                  <div
                    className={`h-4 rounded-full transition-all duration-300 ${
                      totalPercentage >= 90 ? 'bg-red-500' :
                      totalPercentage >= 70 ? 'bg-orange-500' :
                      totalPercentage >= 50 ? 'bg-yellow-500' :
                      'bg-green-500'
                    }`}
                    style={{ width: `${Math.min(100, totalPercentage)}%` }}
                  />
                </div>
                <p className="text-right text-sm mt-1 text-gray-600">
                  {totalPercentage.toFixed(0)}%
                </p>
              </div>

              {/* 各类别预算详情 */}
              {budgets.length > 0 && (
                <div>
                  <h3 className="text-lg font-semibold text-gray-800 mb-3">各类别预算详情</h3>
                  <div className="space-y-3">
                    {budgets.map((budget) => (
                      <div key={`${budget.category}-${budget.period}`} className="border-t border-gray-200 pt-3">
                        <div className="flex justify-between items-center mb-2">
                          <span className="font-medium text-gray-800">
                            {categoryNames[budget.category] || budget.category}
                          </span>
                          <span className="text-sm text-gray-600">
                            已用 ¥{budget.used_amount.toFixed(2)}，剩余 ¥{budget.remaining_amount.toFixed(2)}
                          </span>
                        </div>
                        <div className="w-full bg-gray-200 rounded-full h-2">
                          <div
                            className={`h-2 rounded-full transition-all duration-300 ${
                              budget.percentage >= 90 ? 'bg-red-500' :
                              budget.percentage >= 70 ? 'bg-orange-500' :
                              budget.percentage >= 50 ? 'bg-yellow-500' :
                              'bg-green-500'
                            }`}
                            style={{ width: `${Math.min(100, budget.percentage)}%` }}
                          />
                        </div>
                        <p className="text-right text-xs mt-1 text-gray-600">
                          {budget.percentage.toFixed(0)}%
                        </p>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {budgets.length === 0 && (
                <p className="text-gray-500 text-center py-4">
                  暂无预算，点击上方"预算管理"开始设置
                </p>
              )}
            </div>

            {/* 按类别统计 */}
            <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200 mb-8">
              <h2 className="text-xl font-bold text-gray-800 mb-4">
                📊 按类别统计（{timeRangeLabel}）
              </h2>
              {categoryStats.length > 0 ? (
                <div className="space-y-2">
                  {categoryStats.map((cat) => (
                    <div key={cat.category} className="flex items-center justify-between bg-gray-50 rounded-lg p-3">
                      <span className="font-medium text-gray-800">
                        {categoryNames[cat.category] || cat.category}
                      </span>
                      <div className="flex items-center gap-4">
                        <span className="text-sm text-gray-600">{cat.count} 笔</span>
                        <span className="text-sm text-gray-600">{cat.percentage.toFixed(1)}%</span>
                        <span className="font-bold text-gray-800">¥{cat.amount.toFixed(2)}</span>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-gray-500 text-center py-4">暂无统计数据</p>
              )}
            </div>

            {/* 快速操作 */}
            <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
              <h2 className="text-xl font-bold text-gray-800 mb-4">快速操作</h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <Link
                  href="/budgets"
                  className="px-4 py-3 bg-blue-500 text-white rounded-md hover:bg-blue-600 transition-colors text-center font-medium"
                >
                  管理预算
                </Link>
                <button
                  onClick={() => setIsTransactionDialogOpen(true)}
                  className="px-4 py-3 bg-green-500 text-white rounded-md hover:bg-green-600 transition-colors font-medium"
                >
                  添加交易
                </button>
                <button
                  onClick={() => setIsStatsDialogOpen(true)}
                  className="px-4 py-3 bg-purple-500 text-white rounded-md hover:bg-purple-600 transition-colors font-medium"
                >
                  查看详细统计
                </button>
              </div>
            </div>
          </>
        )}
      </main>

      {/* 交易添加对话框 */}
      <TransactionDialog
        isOpen={isTransactionDialogOpen}
        onClose={() => setIsTransactionDialogOpen(false)}
        onSave={handleSaveTransaction}
      />

      {/* 详细统计对话框 */}
      {isStatsDialogOpen && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg shadow-xl p-6 w-full max-w-4xl max-h-[90vh] overflow-y-auto">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-2xl font-bold text-gray-800">📊 详细统计</h2>
              <button
                onClick={() => setIsStatsDialogOpen(false)}
                className="text-gray-500 hover:text-gray-700"
              >
                <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>

            {/* 时间范围显示 */}
            <div className="mb-6">
              <p className="text-sm text-gray-500">当前选择的时间范围：<span className="font-bold text-blue-600">{timeRangeLabel}</span></p>
            </div>

            {/* 概览统计 */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
              <div className="bg-gray-50 rounded-lg p-4">
                <p className="text-sm text-gray-500 mb-1">总支出</p>
                <p className="text-xl font-bold text-gray-800">¥{stats?.total_expense.toFixed(2) || 0}</p>
              </div>
              <div className="bg-gray-50 rounded-lg p-4">
                <p className="text-sm text-gray-500 mb-1">总收入</p>
                <p className="text-xl font-bold text-green-600">¥{stats?.total_income.toFixed(2) || 0}</p>
              </div>
              <div className="bg-gray-50 rounded-lg p-4">
                <p className="text-sm text-gray-500 mb-1">净收入</p>
                <p className={`text-xl font-bold ${stats?.net_income >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                  ¥{stats?.net_income.toFixed(2) || 0}
                </p>
              </div>
              <div className="bg-gray-50 rounded-lg p-4">
                <p className="text-sm text-gray-500 mb-1">交易笔数</p>
                <p className="text-xl font-bold text-gray-800">{stats?.transaction_count || 0}</p>
              </div>
            </div>

            {/* 按类别统计 */}
            <div className="mb-6">
              <h3 className="text-lg font-semibold text-gray-800 mb-3">
                按类别统计（{timeRangeLabel}）
              </h3>
              {categoryStats.length > 0 ? (
                <div className="space-y-2">
                  {categoryStats.map((cat) => (
                    <div key={cat.category} className="flex items-center justify-between bg-gray-50 rounded-lg p-3">
                      <span className="font-medium text-gray-800">
                        {categoryNames[cat.category] || cat.category}
                      </span>
                      <div className="flex items-center gap-4">
                        <span className="text-sm text-gray-600">{cat.count} 笔</span>
                        <span className="text-sm text-gray-600">{cat.percentage.toFixed(1)}%</span>
                        <span className="font-bold text-gray-800">¥{cat.amount.toFixed(2)}</span>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-gray-500 text-center py-4">暂无统计数据</p>
              )}
            </div>

            <button
              onClick={() => setIsStatsDialogOpen(false)}
              className="w-full px-4 py-2 bg-gray-200 text-gray-800 rounded-md hover:bg-gray-300 transition-colors"
            >
              关闭
            </button>
          </div>
        </div>
      )}
    </div>
  );
}