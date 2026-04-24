"""
Core posting logic — creates double-entry journal entries
for the four supported business operations.
"""

from database.connection import SessionLocal
from database.models import JournalEntry


# ─── Invoice: Customer owes us money ──────────────────────────────────
# Debit  1100 (Accounts Receivable)  ← asset increases
# Credit 4000 (Revenue)              ← income increases

def create_invoice(customer_id: int, amount: float, description: str):
    """
    Record a customer invoice.
    Customer now owes us money (AR up), Revenue is recognized.
    """
    db = SessionLocal()
    try:
        entry1 = JournalEntry(
            description=description,
            partner_id=customer_id,
            account_id="1100",
            debit=amount,
            credit=0.0,
        )
        entry2 = JournalEntry(
            description=description,
            partner_id=customer_id,
            account_id="4000",
            debit=0.0,
            credit=amount,
        )
        db.add_all([entry1, entry2])
        db.commit()
    finally:
        db.close()


# ─── Payment from Customer: Cash in, AR down ──────────────────────────
# Debit  1000 (Cash)                 ← asset increases
# Credit 1100 (Accounts Receivable)  ← asset decreases

def create_payment_from_customer(customer_id: int, amount: float, description: str):
    """
    Record a payment received from a customer.
    Cash increases, Accounts Receivable decreases.
    """
    db = SessionLocal()
    try:
        entry1 = JournalEntry(
            description=description,
            partner_id=customer_id,
            account_id="1000",
            debit=amount,
            credit=0.0,
        )
        entry2 = JournalEntry(
            description=description,
            partner_id=customer_id,
            account_id="1100",
            debit=0.0,
            credit=amount,
        )
        db.add_all([entry1, entry2])
        db.commit()
    finally:
        db.close()


# ─── Vendor Bill: We owe vendor money ─────────────────────────────────
# Debit  5000 (Expense)              ← expense increases
# Credit 2000 (Accounts Payable)     ← liability increases

def create_vendor_bill(vendor_id: int, amount: float, description: str):
    """
    Record a bill received from a vendor.
    Expense is recognized, Accounts Payable increases (we owe money).
    """
    db = SessionLocal()
    try:
        entry1 = JournalEntry(
            description=description,
            partner_id=vendor_id,
            account_id="5000",
            debit=amount,
            credit=0.0,
        )
        entry2 = JournalEntry(
            description=description,
            partner_id=vendor_id,
            account_id="2000",
            debit=0.0,
            credit=amount,
        )
        db.add_all([entry1, entry2])
        db.commit()
    finally:
        db.close()


# ─── Payment to Vendor: Cash out, AP down ─────────────────────────────
# Debit  2000 (Accounts Payable)     ← liability decreases
# Credit 1000 (Cash)                 ← asset decreases

def create_payment_to_vendor(vendor_id: int, amount: float, description: str):
    """
    Record a payment made to a vendor.
    Accounts Payable decreases, Cash decreases.
    """
    db = SessionLocal()
    try:
        entry1 = JournalEntry(
            description=description,
            partner_id=vendor_id,
            account_id="2000",
            debit=amount,
            credit=0.0,
        )
        entry2 = JournalEntry(
            description=description,
            partner_id=vendor_id,
            account_id="1000",
            debit=0.0,
            credit=amount,
        )
        db.add_all([entry1, entry2])
        db.commit()
    finally:
        db.close()