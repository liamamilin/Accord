# Accord Web

Accord 项目的 Next.js 前端应用。

## 安装

```bash
cd web
npm install
```

## 运行

### 开发模式

```bash
npm run dev
```

访问 http://localhost:3000

### 生产构建

```bash
npm run build
npm start
```

## 技术栈

- Next.js 14 - React 框架
- React 18 - UI 库
- TypeScript - 类型安全
- Tailwind CSS - 样式框架
- Recharts - 图表库
- Zustand - 状态管理
- Axios - HTTP 客户端

## 项目结构

```
web/
├── app/              # Next.js App Router
│   ├── page.tsx      # 首页
│   ├── layout.tsx    # 布局
│   └── globals.css   # 全局样式
├── components/       # React 组件（待创建）
├── lib/              # 工具函数（待创建）
└── public/           # 静态资源
```

## 开发计划

- [ ] 实现仪表盘页面
- [ ] 实现预算管理页面
- [ ] 实现交易管理页面
- [ ] 实现数据分析页面
- [ ] 集成图表组件
- [ ] 添加响应式设计

## API 集成

前端通过 API 代理与后端通信。API 请求会自动转发到 `http://localhost:8000`。

```typescript
// 示例：获取预算状态
const response = await fetch('/api/budgets/status?period=monthly');
const budgets = await response.json();
```