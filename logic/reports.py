"""
Reporting logic — Profit & Loss and Partner Ledger.
Uses raw SQL for clarity and direct DataFrame output.
"""

import pandas as pd
from sqlalchemy import text
from database.connection import engine


# ─── Profit & Loss Report ─────────────────────────────────────────────
# Revenue (account 4000) — Expenses (account 5000) = Net Profit/Loss

def get_profit_loss():
    """
    Returns a DataFrame with the simplified P&L statement.
    
    Logic:
      - Revenue = sum of credit on account 4000 minus sum of debit on 4000
      - Expenses = sum of debit on account 5000 minus sum of credit on 5000
      - Net Profit = Revenue - Expenses
    """
    query = text("""
        SELECT
            account_id,
            COALESCE(SUM(debit), 0)  AS total_debit,
            COALESCE(SUM(credit), 0) AS total_credit
        FROM journal_entries
        WHERE account_id IN ('4000', '5000')
        GROUP BY account_id
    """)

    with engine.connect() as conn:
        df = pd.read_sql_query(query, conn)

    # Calculate net amounts per account
    revenue = 0.0
    expenses = 0.0

    for _, row in df.iterrows():
        if row["account_id"] == "4000":
            # Revenue: credit increases it, debit decreases it
            revenue = row["total_credit"] - row["total_debit"]
        elif row["account_id"] == "5000":
            # Expenses: debit increases them, credit decreases them
            expenses = row["total_debit"] - row["total_credit"]

    net_profit = revenue - expenses

    # Build a clean report DataFrame
    report = pd.DataFrame([
        {"Line": "Revenue",                "Account": "4000", "Amount": round(revenue, 2)},
        {"Line": "Expenses",               "Account": "5000", "Amount": round(expenses, 2)},
        {"Line": "Net Profit / (Loss)",    "Account": "",     "Amount": round(net_profit, 2)},
    ])

    return report


# ─── Partner Ledger ───────────────────────────────────────────────────
# All journal entries linked to a specific partner

def get_partner_ledger(partner_id: int):
    """
    Returns a DataFrame with all journal entries for a given partner,
    along with a running balance.

    Balance logic:
      - For customers: debit on 1100 means they owe more, credit on 1100 means they paid.
      - For vendors:   credit on 2000 means we owe more, debit on 2000 means we paid.
    """
    query = text("""
        SELECT
            je.date,
            je.description,
            je.account_id,
            je.debit,
            je.credit,
            p.name AS partner_name,
            p.type AS partner_type
        FROM journal_entries je
        JOIN partners p ON je.partner_id = p.id
        WHERE je.partner_id = :partner_id
        ORDER BY je.date ASC, je.id ASC
    """)

    with engine.connect() as conn:
        df = pd.read_sql_query(query, conn, params={"partner_id": partner_id})

    if df.empty:
        return df, 0.0

    # Determine balance direction based on partner type
    partner_type = df.iloc[0]["partner_type"]

    # Calculate running balance
    balances = []
    running = 0.0

    for _, row in df.iterrows():
        if partner_type == "customer":
            # Customer balance: AR (1100) debit = they owe more
            if row["account_id"] == "1100":
                running += row["debit"] - row["credit"]
            # When they pay (1000 debit / 1100 credit), balance decreases
            elif row["account_id"] == "1000":
                running -= row["debit"] - row["credit"]
        else:  # vendor
            # Vendor balance: AP (2000) credit = we owe more
            if row["account_id"] == "2000":
                running += row["credit"] - row["debit"]
            # When we pay (2000 debit / 1000 credit), balance decreases
            elif row["account_id"] == "1000":
                running -= row["credit"] - row["debit"]

        balances.append(round(running, 2))

    df["balance"] = balances
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d %H:%M")
    df = df.rename(columns={
        "account_id": "Account",
        "partner_name": "Partner",
        "partner_type": "Type",
    })

    final_balance = balances[-1] if balances else 0.0

    return df, round(final_balance, 2)


# ─── Cash Balance ─────────────────────────────────────────────────────

def get_cash_balance():
    """
    Returns the current cash balance (account 1000).
    Debit increases cash, credit decreases it.
    """
    query = text("""
        SELECT
            COALESCE(SUM(debit), 0) - COALESCE(SUM(credit), 0) AS balance
        FROM journal_entries
        WHERE account_id = '1000'
    """)

    with engine.connect() as conn:
        result = conn.execute(query).scalar()

    return round(result, 2)