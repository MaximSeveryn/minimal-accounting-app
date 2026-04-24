# Minimal Accounting Web App

A minimal accounting web application built with **Python** and **Streamlit**.
Demonstrates core double-entry bookkeeping logic with a fixed chart of accounts.

---

## Features

- **4 business operations:**
  - Customer Invoice (AR ↑, Revenue ↑)
  - Payment from Customer (Cash ↑, AR ↓)
  - Vendor Bill (Expense ↑, AP ↑)
  - Payment to Vendor (AP ↓, Cash ↓)
- **Simplified Profit & Loss report** (Revenue − Expenses)
- **Partner Ledger** with running balance for each customer/vendor
- **Fixed chart of accounts** (no account management)

---

## Chart of Accounts

| ID   | Name                 | Type      |
|------|----------------------|-----------|
| 1000 | Cash                 | Asset     |
| 1100 | Accounts Receivable  | Asset     |
| 2000 | Accounts Payable     | Liability |
| 4000 | Revenue              | Income    |
| 5000 | Expense              | Expense   |

---

## Tech Stack

- **Python 3.12**
- **Streamlit** (UI)
- **SQLAlchemy** (ORM)
- **SQLite** (database)
- **Pandas** (reports)
- **Docker** (containerization)

---

## Project Structure
accounting-web-app/
├── app.py                    # Streamlit entry point
├── Dockerfile                # Docker image definition
├── docker-compose.yml        # Docker Compose config
├── requirements.txt          # Python dependencies
│
├── database/
│   ├── connection.py         # DB engine, session, init
│   └── models.py             # Partner & JournalEntry ORM models
│
├── logic/
│   ├── postings.py           # Double-entry posting functions
│   └── reports.py            # P&L and Partner Ledger queries
│
├── ui/
│   ├── sidebar.py            # Navigation sidebar
│   ├── components/
│   │   └── forms.py          # Reusable transaction forms
│   └── pages/
│       ├── journal.py        # Journal page (entries + forms)
│       ├── profit_loss.py    # P&L report page
│       └── partner_ledger.py # Partner ledger page
│
├── utils/
│   └── constants.py          # Chart of accounts, seed data
│
└── data/
    └── accounting.db         # SQLite database (auto-created)

---

## How to Run

### Option 1: Docker (recommended)

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or with plain Docker
docker build -t accounting-app .
docker run -p 8501:8501 accounting-app
Open http://localhost:8501
```

### Option 2: Local python

# Create and activate virtual environment
python -m venv venv

# Activate (Windows PowerShell)
venv\Scripts\Activate.ps1

# Activate (Mac / Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
Open http://localhost:8501

---

## How It Works

Every business transaction creates **two journal entries** (double-entry bookkeeping):

| Operation              | Debit | Credit | Effect                          |
|------------------------|-------|--------|---------------------------------|
| Customer Invoice       | 1100  | 4000   | Customer owes money, Revenue up |
| Payment from Customer  | 1000  | 1100   | Cash in, AR down                |
| Vendor Bill            | 5000  | 2000   | Expense up, We owe vendor       |
| Payment to Vendor      | 2000  | 1000   | AP down, Cash out               |

## Design Decisions

- **SQLite** over PostgreSQL — zero configuration, single file, perfect for a minimal app
- **SQLAlchemy ORM** — clean model definitions, easy to read and maintain
- **Raw SQL for reports** — P&L and ledger queries are simple aggregations; ORM would add unnecessary complexity
- **Fixed accounts** — as required by the task, no account management UI
- **No authentication** — explicitly listed as an acceptable simplification
- **Seed data** — 6 test partners pre-loaded on first run for immediate testing

## Simplifications

As allowed by the task:

- Fixed chart of accounts
- Narrow set of business operations
- Simplified partner handling (name + type only)
- No tax engine
- No multi-currency support
- No reconciliation logic
- No permissions / authentication

---
