# MoneyBook Pro - Data Model

## Database Schema

### Tables

#### transactions
Stores all financial transactions.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique transaction ID |
| amount | DECIMAL(10,2) | NOT NULL | Transaction amount |
| description | TEXT | NOT NULL | Transaction description |
| category | TEXT | NOT NULL | Transaction category |
| date | DATETIME | NOT NULL | Transaction date |
| transaction_type | TEXT | NOT NULL, CHECK | 'income' or 'expense' |
| account | TEXT | NULL | Associated account name |
| notes | TEXT | NULL | Additional notes |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Record creation time |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Last update time |

**Indexes:**
- `idx_transactions_date` on `date`
- `idx_transactions_category` on `category`
- `idx_transactions_type` on `transaction_type`

#### budgets
Stores budget allocations by category.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique budget ID |
| category | TEXT | NOT NULL | Budget category |
| amount | DECIMAL(10,2) | NOT NULL | Budget amount |
| period | TEXT | NOT NULL, CHECK | 'daily', 'weekly', 'monthly', 'yearly' |
| start_date | DATETIME | NOT NULL | Budget start date |
| end_date | DATETIME | NULL | Budget end date (optional) |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Record creation time |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Last update time |

**Indexes:**
- `idx_budgets_category` on `category`

#### goals
Stores financial goals.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique goal ID |
| name | TEXT | NOT NULL | Goal name |
| target_amount | DECIMAL(10,2) | NOT NULL | Target amount |
| current_amount | DECIMAL(10,2) | DEFAULT 0 | Current progress |
| target_date | DATETIME | NOT NULL | Target completion date |
| description | TEXT | NULL | Goal description |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Record creation time |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Last update time |

**Indexes:**
- `idx_goals_target_date` on `target_date`

#### accounts
Stores financial accounts.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique account ID |
| name | TEXT | NOT NULL, UNIQUE | Account name |
| account_type | TEXT | NOT NULL | Account type |
| balance | DECIMAL(10,2) | DEFAULT 0 | Current balance |
| currency | TEXT | DEFAULT 'USD' | Currency code |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Record creation time |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Last update time |

## Relationships

- Transactions can be associated with accounts (optional)
- Budgets are linked to categories (many-to-one relationship with transaction categories)
- Goals are independent entities

## Domain Models

See `src/core/models.py` for Python dataclass definitions that map to these database tables.

