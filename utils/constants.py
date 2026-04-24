"""
Fixed chart of accounts and system constants.
Accounts are immutable — no account management is needed.
"""

# ─── Chart of Accounts ────────────────────────────────────────────────
# Structure: { "ID": "Name", "Type" }

ACCOUNTS = {
    "1000": {
        "id": "1000",
        "name": "Cash",
        "type": "asset",
    },
    "1100": {
        "id": "1100",
        "name": "Accounts Receivable",
        "type": "asset",
    },
    "2000": {
        "id": "2000",
        "name": "Accounts Payable",
        "type": "liability",
    },
    "4000": {
        "id": "4000",
        "name": "Revenue",
        "type": "income",
    },
    "5000": {
        "id": "5000",
        "name": "Expense",
        "type": "expense",
    },
}

# ─── Partner types ────────────────────────────────────────────────────

PARTNER_TYPES = {
    "customer": "Customer",
    "vendor": "Vendor",
}

# ─── Seed partners (inserted into DB on first run) ────────────────────

SEED_PARTNERS = [
    {"name": "Romashka LLC", "type": "customer"},
    {"name": "Vasylenko FOP", "type": "customer"},
    {"name": "Mriya LLC", "type": "customer"},
    {"name": "Skhid Supplier", "type": "vendor"},
    {"name": "Mebli-Service LLC", "type": "vendor"},
    {"name": "Koval FOP", "type": "vendor"},
]

# ─── Business operation types ─────────────────────────────────────────

OPERATION_TYPES = {
    "invoice": "Customer Invoice",
    "payment_in": "Payment from Customer",
    "bill": "Vendor Bill",
    "payment_out": "Payment to Vendor",
}