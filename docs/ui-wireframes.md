# MoneyBook Pro - UI Wireframes & Design Notes

## Main Window Layout

```
┌─────────────────────────────────────────────────────────┐
│ MoneyBook Pro                                    [⚙️] [❌]│
├─────────────────────────────────────────────────────────┤
│ [Dashboard] [Transactions] [Budgets] [Goals] [Reports] │
├─────────────────────────────────────────────────────────┤
│                                                         │
│                    Main Content Area                    │
│                                                         │
│                                                         │
│                                                         │
│                                                         │
│                                                         │
│                                                         │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## Dashboard View

- **Summary Cards:**
  - Total Income (current month)
  - Total Expenses (current month)
  - Net Balance
  - Budget Status (over/under)
  - Active Goals Progress

- **Recent Transactions Table:**
  - Last 10 transactions
  - Quick actions (edit, delete)

- **Quick Stats:**
  - Top spending categories
  - Budget alerts

## Transactions View

- **Transaction List:**
  - Table with columns: Date, Description, Category, Amount, Type, Account
  - Sortable columns
  - Filter by date range, category, type
  - Search functionality

- **Actions:**
  - Add Transaction button
  - Edit/Delete actions per row
  - Bulk operations

- **Transaction Form:**
  - Amount input
  - Description input
  - Category dropdown/autocomplete
  - Date picker
  - Type selector (Income/Expense)
  - Account selector (optional)
  - Notes text area

## Budgets View

- **Budget List:**
  - Category, Amount, Period, Status, Progress bar
  - Visual indicators for over/under budget

- **Actions:**
  - Create Budget button
  - Edit/Delete per budget

- **Budget Form:**
  - Category input
  - Amount input
  - Period selector
  - Date range picker

## Goals View

- **Goals List:**
  - Goal name, Target amount, Current progress, Progress bar, Days remaining

- **Actions:**
  - Create Goal button
  - Edit/Delete per goal
  - Update Progress action

- **Goal Form:**
  - Name input
  - Target amount input
  - Current amount input
  - Target date picker
  - Description text area

## Reports View

- **Report Type Selector:**
  - Income vs Expense
  - Category Breakdown
  - Budget Performance
  - Custom date range

- **Report Display:**
  - Charts/graphs (bar, pie, line)
  - Data tables
  - Export options (CSV, PDF)

## Design Principles

- Clean and minimal interface
- Consistent color scheme
- Responsive layout
- Clear visual hierarchy
- Accessible design (WCAG guidelines)
- Dark mode support (future)

