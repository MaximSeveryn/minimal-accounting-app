"""
Reusable form components for creating business transactions.
Each form collects inputs and calls the appropriate posting function.
"""

import streamlit as st
from database.connection import SessionLocal
from database.models import Partner
from logic.postings import (
    create_invoice,
    create_payment_from_customer,
    create_vendor_bill,
    create_payment_to_vendor,
)


# ─── Helper: load partners by type ────────────────────────────────────

def _get_partners_by_type(partner_type: str):
    """Fetch partners filtered by type from the database."""
    db = SessionLocal()
    try:
        return db.query(Partner).filter(Partner.type == partner_type).all()
    finally:
        db.close()


def _partner_selectbox(partners, label: str):
    """Render a selectbox and return the selected partner object."""
    options = {p.name: p for p in partners}
    selected_name = st.selectbox(label, list(options.keys()))
    return options[selected_name]


# ─── Invoice Form ─────────────────────────────────────────────────────

def render_invoice_form():
    """
    Form: create a customer invoice.
    Debit 1100 (AR), Credit 4000 (Revenue).
    """
    customers = _get_partners_by_type("customer")
    if not customers:
        st.warning("No customers found. Seed the database first.")
        return

    with st.form("invoice_form", clear_on_submit=True):
        customer = _partner_selectbox(customers, "Customer")
        amount = st.number_input("Amount", min_value=0.01, value=1000.00, step=100.00)
        description = st.text_input("Description", value="Services rendered")

        submitted = st.form_submit_button("📄 Create Invoice")
        if submitted:
            full_desc = f"Invoice: {description} — {customer.name}"
            create_invoice(customer.id, amount, full_desc)
            st.success(f"Invoice created: {customer.name} — {amount:,.2f}")
            st.rerun()


# ─── Payment from Customer Form ───────────────────────────────────────

def render_payment_in_form():
    """
    Form: record a payment received from a customer.
    Debit 1000 (Cash), Credit 1100 (AR).
    """
    customers = _get_partners_by_type("customer")
    if not customers:
        st.warning("No customers found.")
        return

    with st.form("payment_in_form", clear_on_submit=True):
        customer = _partner_selectbox(customers, "Customer")
        amount = st.number_input("Amount", min_value=0.01, value=500.00, step=100.00)
        description = st.text_input("Description", value="Payment received")

        submitted = st.form_submit_button("💰 Record Payment")
        if submitted:
            full_desc = f"Payment from: {description} — {customer.name}"
            create_payment_from_customer(customer.id, amount, full_desc)
            st.success(f"Payment recorded: {customer.name} — {amount:,.2f}")
            st.rerun()


# ─── Vendor Bill Form ─────────────────────────────────────────────────

def render_vendor_bill_form():
    """
    Form: record a bill received from a vendor.
    Debit 5000 (Expense), Credit 2000 (AP).
    """
    vendors = _get_partners_by_type("vendor")
    if not vendors:
        st.warning("No vendors found.")
        return

    with st.form("vendor_bill_form", clear_on_submit=True):
        vendor = _partner_selectbox(vendors, "Vendor")
        amount = st.number_input("Amount", min_value=0.01, value=800.00, step=100.00)
        description = st.text_input("Description", value="Materials purchased")

        submitted = st.form_submit_button("🧾 Record Bill")
        if submitted:
            full_desc = f"Bill from: {description} — {vendor.name}"
            create_vendor_bill(vendor.id, amount, full_desc)
            st.success(f"Bill recorded: {vendor.name} — {amount:,.2f}")
            st.rerun()


# ─── Payment to Vendor Form ───────────────────────────────────────────

def render_payment_out_form():
    """
    Form: record a payment made to a vendor.
    Debit 2000 (AP), Credit 1000 (Cash).
    """
    vendors = _get_partners_by_type("vendor")
    if not vendors:
        st.warning("No vendors found.")
        return

    with st.form("payment_out_form", clear_on_submit=True):
        vendor = _partner_selectbox(vendors, "Vendor")
        amount = st.number_input("Amount", min_value=0.01, value=400.00, step=100.00)
        description = st.text_input("Description", value="Payment to vendor")

        submitted = st.form_submit_button("💸 Record Payment")
        if submitted:
            full_desc = f"Payment to: {description} — {vendor.name}"
            create_payment_to_vendor(vendor.id, amount, full_desc)
            st.success(f"Payment recorded: {vendor.name} — {amount:,.2f}")
            st.rerun()