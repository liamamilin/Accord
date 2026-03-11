export interface Transaction {
  id: number;
  date: string;
  amount: number;
  category: string;
  type: 'expense' | 'income';
  account?: string;
  note?: string;
  created_at?: string;
}

export interface Budget {
  id: number;
  category: string;
  amount: number;
  period: 'monthly' | 'yearly';
  created_at?: string;
}

export interface BudgetStatus {
  category: string;
  budget_amount: number;
  used_amount: number;
  remaining_amount: number;
  percentage: number;
  period: string;
}

export interface SummaryStats {
  total_expense: number;
  total_income: number;
  net_income: number;
  transaction_count: number;
}

export interface CategoryStats {
  category: string;
  amount: number;
  percentage: number;
  count: number;
}

export interface ApiResponse<T = any> {
  success: boolean;
  message: string;
  data?: T;
}