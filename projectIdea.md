# Personal Finance Tracker - Project Specification

## 1. Project Overview

**Name:** Personal Finance Tracker (CLI)  
**Purpose:** A command-line application to track personal and small business (kirana store) financial transactions.  
**Target Users:** Small business owners, freelancers, anyone managing daily expenses and income.  
**Language:** Python 3.x  
**Scope:** Phase-based development starting with MVP, expandable to web/mobile.

---

## 2. Core Features

### Phase 1 - MVP (Minimum Viable Product)
- Add income and expense transactions
- View all transactions
- Persistent data storage (JSON)
- Basic CLI menu interface

### Phase 2 - Enhanced Functionality
- Transaction categorization
- Daily summary report
- Filter transactions by date range
- Filter transactions by category

### Phase 3 - Advanced Features
- Monthly summary with analytics
- Budget tracking (set budget limits per category)
- Transaction editing and deletion
- Search transactions by description

### Phase 4 - Future Enhancements (Out of scope for now)
- Export to CSV
- Multi-user support
- Database migration (SQLite)
- Web interface (Flask/Django)
- Data visualization (charts/graphs)

---

## 3. Data Model

### Transaction Entity
```
Transaction:
  - id: unique identifier (UUID or timestamp-based)
  - amount: decimal (positive number)
  - type: "income" | "expense"
  - category: string (predefined list)
  - description: string (optional)
  - date: ISO 8601 date format
  - created_at: timestamp
```

### Categories (Configurable)
**Expense Categories:** Food, Rent, Utilities, Transportation, Healthcare, Entertainment, Other  
**Income Categories:** Salary, Business, Freelance, Investments, Other

---

## 4. Project Structure

```
personal_finance_tracker/
│
├── main.py                 # CLI entry point and menu
├── models/
│   └── transaction.py      # Transaction data class
│
├── services/
│   ├── __init__.py
│   ├── transaction_service.py    # Business logic for transactions
│   └── report_service.py         # Report generation logic
│
├── storage/
│   ├── __init__.py
│   └── json_storage.py     # JSON persistence layer
│
├── utils/
│   ├── __init__.py
│   ├── validators.py       # Input validation
│   ├── formatters.py       # Output formatting
│   └── date_utils.py       # Date parsing and manipulation
│
├── constants.py            # Categories, configurations
├── config.py               # File paths, settings
│
├── data/
│   └── transactions.json   # Data storage file
│
├── tests/
│   ├── __init__.py
│   ├── test_transaction_service.py
│   ├── test_storage.py
│   └── test_utils.py
│
└── README.md               # Project documentation
```

---

## 5. Technical Requirements

### Dependencies
- Python 3.8+
- Standard library only (for Phase 1-2)
- Optional: pytest (for testing)

### Code Principles
- **Separation of Concerns:** Each module has a single responsibility
- **DRY (Don't Repeat Yourself):** Reusable utility functions
- **SOLID Principles:** Especially Single Responsibility and Dependency Inversion
- **Error Handling:** Graceful error messages for invalid inputs
- **Type Hints:** Use Python type annotations for clarity

---

## 6. Development Phases

### Phase 1: Foundation & MVP
**Goal:** Add and view transactions (in-memory + persistence)
- Create Transaction model
- Implement basic CLI menu
- Add transaction to list
- View all transactions
- Save/load from JSON

### Phase 2: Organization & Filtering
**Goal:** Organize transactions by category and date
- Define transaction categories
- Add category selection during transaction creation
- Filter transactions by date range
- Generate daily summary report

### Phase 3: Analytics & Management
**Goal:** Provide insights and data management
- Monthly summary with totals by category
- Edit/delete existing transactions
- Search functionality
- Budget limit warnings (optional)

### Phase 4: Refactor & Polish
**Goal:** Clean up code, add tests, improve UX
- Unit tests for all services
- Error handling improvements
- Code documentation
- Performance optimizations

---

## 7. API/Interface Design

### CLI Menu Structure
```
=== Personal Finance Tracker ===
1. Add Transaction
2. View All Transactions
3. View Summary (Daily/Monthly)
4. Filter Transactions
5. Edit Transaction
6. Delete Transaction
7. Exit

Enter choice:
```

### Sample Transaction Flow
```
User selects: Add Transaction
  → Enter amount: 500
  → Select type (Income/Expense): Expense
  → Select category: Food
  → Enter description (optional): Groceries
  → Confirm and save
```

---

## 8. Success Criteria

### Phase 1 Complete When:
- ✅ User can add transactions via CLI
- ✅ Transactions persist to JSON file
- ✅ User can view all saved transactions
- ✅ Invalid inputs are handled gracefully

### Phase 2 Complete When:
- ✅ Transactions are categorized
- ✅ Daily summary shows income/expense totals
- ✅ Date range filtering works
- ✅ Category filtering works

### Phase 3 Complete When:
- ✅ Monthly analytics available
- ✅ Edit/delete functionality works
- ✅ Search by description works
- ✅ All edge cases handled

### Phase 4 Complete When:
- ✅ >80% code coverage with tests
- ✅ Code follows PEP 8 style guide
- ✅ README with setup instructions
- ✅ No bugs in happy path and error paths

---

## 9. Learning Outcomes

By building this project, you will understand:
1. **Modularity** - Why code is split into logical components
2. **Separation of Concerns** - Each module's single responsibility
3. **Data Persistence** - How to save/load data reliably
4. **Clean Code** - Readable, maintainable code structure
5. **Error Handling** - Defensive programming practices
6. **Testing** - Writing unit tests for business logic
7. **Scalability** - How to extend the project without breaking existing code

---

## 10. Migration Path

Once MVP is complete, you can:
- Migrate to SQLite database (replace json_storage.py)
- Create web API (Flask/FastAPI)
- Build web dashboard (React/Vue)
- Add mobile app (React Native)
- Scale to multi-tenant SaaS

All without rewriting core business logic (services/ folder remains intact).
