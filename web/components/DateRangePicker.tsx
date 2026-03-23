'use client';

import { useState, useEffect } from 'react';

type TimeRange = 'today' | 'week' | 'month' | 'year' | 'all' | 'custom';
type DateMode = 'period' | 'date' | 'month';

interface DateRangePickerProps {
  value: {
    mode: DateMode;
    period?: TimeRange;
    date?: string;
    startDate?: string;
    endDate?: string;
    month?: string;
  };
  onChange: (value: any) => void;
}

export default function DateRangePicker({ value, onChange }: DateRangePickerProps) {
  const [mode, setMode] = useState<DateMode>(value.mode || 'period');
  const [period, setPeriod] = useState<TimeRange>(value.period || 'month');
  const [date, setDate] = useState<string>(value.date || new Date().toISOString().split('T')[0]);
  const [startDate, setStartDate] = useState<string>(value.startDate || new Date().toISOString().split('T')[0]);
  const [endDate, setEndDate] = useState<string>(value.endDate || new Date().toISOString().split('T')[0]);
  const [month, setMonth] = useState<string>(value.month || new Date().toISOString().slice(0, 7));

  // 同步 value prop 到本地状态
  useEffect(() => {
    setMode(value.mode || 'period');
    setPeriod(value.period || 'month');
    setDate(value.date || new Date().toISOString().split('T')[0]);
    setStartDate(value.startDate || new Date().toISOString().split('T')[0]);
    setEndDate(value.endDate || new Date().toISOString().split('T')[0]);
    setMonth(value.month || new Date().toISOString().slice(0, 7));
  }, [value]);

  const handleModeChange = (newMode: DateMode) => {
    setMode(newMode);
    onChange({
      mode: newMode,
      period: newMode === 'period' ? period : undefined,
      date: newMode === 'date' ? date : undefined,
      startDate: newMode === 'date' && date ? date : newMode === 'date' ? undefined : value.startDate,
      endDate: newMode === 'date' && date ? date : newMode === 'date' ? undefined : value.endDate,
      month: newMode === 'month' ? month : undefined,
    });
  };

  const handlePeriodChange = (newPeriod: TimeRange) => {
    setPeriod(newPeriod);
    onChange({
      mode: 'period',
      period: newPeriod,
    });
  };

  const handleDateChange = (newDate: string) => {
    setDate(newDate);
    onChange({
      mode: 'date',
      date: newDate,
      startDate: newDate,
      endDate: newDate,
    });
  };

  const handleStartDateChange = (newStartDate: string) => {
    setStartDate(newStartDate);
    onChange({
      mode: 'date',
      startDate: newStartDate,
      endDate: endDate,
    });
  };

  const handleEndDateChange = (newEndDate: string) => {
    setEndDate(newEndDate);
    onChange({
      mode: 'date',
      startDate: startDate,
      endDate: newEndDate,
    });
  };

  const handleMonthChange = (newMonth: string) => {
    setMonth(newMonth);
    onChange({
      mode: 'month',
      month: newMonth,
    });
  };

  const timeRangeLabels: Record<TimeRange, string> = {
    today: '今天',
    week: '本周',
    month: '本月',
    year: '今年',
    all: '全部',
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-4 border border-gray-200">
      <div className="flex items-center gap-4 mb-4">
        <span className="text-sm font-medium text-gray-700">时间选择：</span>
        <div className="flex gap-2">
          <button
            onClick={() => handleModeChange('period')}
            className={`px-3 py-1.5 rounded-md transition-colors text-sm ${
              mode === 'period'
                ? 'bg-blue-500 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            预设范围
          </button>
          <button
            onClick={() => handleModeChange('date')}
            className={`px-3 py-1.5 rounded-md transition-colors text-sm ${
              mode === 'date'
                ? 'bg-blue-500 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            自定义日期
          </button>
          <button
            onClick={() => handleModeChange('month')}
            className={`px-3 py-1.5 rounded-md transition-colors text-sm ${
              mode === 'month'
                ? 'bg-blue-500 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            按月选择
          </button>
        </div>
      </div>

      {mode === 'period' && (
        <div className="flex items-center gap-2">
          {(['today', 'week', 'month', 'year', 'all'] as TimeRange[]).map((range) => (
            <button
              key={range}
              onClick={() => handlePeriodChange(range)}
              className={`px-4 py-2 rounded-md transition-colors text-sm ${
                period === range
                  ? 'bg-blue-500 text-white'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
            >
              {timeRangeLabels[range]}
            </button>
          ))}
        </div>
      )}

      {mode === 'date' && (
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2">
            <label className="text-sm text-gray-600">开始日期：</label>
            <input
              type="date"
              value={startDate}
              onChange={(e) => handleStartDateChange(e.target.value)}
              className="px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div className="flex items-center gap-2">
            <label className="text-sm text-gray-600">结束日期：</label>
            <input
              type="date"
              value={endDate}
              onChange={(e) => handleEndDateChange(e.target.value)}
              className="px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>
      )}

      {mode === 'month' && (
        <div className="flex items-center gap-2">
          <label className="text-sm text-gray-600">选择月份：</label>
          <input
            type="month"
            value={month}
            onChange={(e) => handleMonthChange(e.target.value)}
            className="px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
      )}
    </div>
  );
}