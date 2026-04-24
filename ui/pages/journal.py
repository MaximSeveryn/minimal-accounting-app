"""
Journal page — shows all journal entries and provides forms
to create new business transactions.
"""

import streamlit as st
import pandas as pd
from sqlalchemy import text
from database.connection import engine
from ui.components.forms import (
    render_invoice_form,
    render_payment_in_form,
    render_vendor_bill_form,
    render_payment_out_form,
)


def show_journal():
    """Main journal page with transaction forms and entry history."""
    st.header("📝 Journal")

    # ─── Quick stats ──────────────────────────────────────────────
    col1, col2, col3 = st.columns(3)
    with col1:
        entries_count = _get_entry_count()
        st.metric("Total Entries", entries_count)
    with col2:
        cash_balance = _get_cash_balance()
        st.metric("Cash Balance", f"{cash_balance:,.2f}")
    with col3:
        pending_ar = _get_pending_ar()
        st.metric("Pending AR", f"{pending_ar:,.2f}")

    st.markdown("---")

    # ─── Transaction forms (collapsible) ──────────────────────────
    col_left, col_right = st.columns(2)

    with col_left:
        with st.expander("📄 New Customer Invoice", expanded=False):
            render_invoice_form()

        with st.expander("🧾 New Vendor Bill", expanded=False):
            render_vendor_bill_form()

    with col_right:
        with st.expander("💰 Payment from Customer", expanded=False):
            render_payment_in_form()

        with st.expander("💸 Payment to Vendor", expanded=False):
            render_payment_out_form()

    st.markdown("---")

    # ─── Journal entries table ────────────────────────────────────
    st.subheader("📋 All Journal Entries")
    df = _get_all_entries()
    if df.empty:
        st.info("No journal entries yet. Create a transaction above.")
    else:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
        )


# ─── Helper queries ───────────────────────────────────────────────────

def _get_entry_count():
    query = text("SELECT COUNT(*) FROM journal_entries")
    with engine.connect() as conn:
        return conn.execute(query).scalar()


def _get_cash_balance():
    query = text("""
        SELECT COALESCE(SUM(debit) - SUM(credit), 0)
        FROM journal_entries
        WHERE account_id = '1000'
    """)
    with engine.connect() as conn:
        return round(conn.execute(query).scalar(), 2)


def _get_pending_ar():
    query = text("""
        SELECT COALESCE(SUM(debit) - SUM(credit), 0)
        FROM journal_entries
        WHERE account_id = '1100'
    """)
    with engine.connect() as conn:
        return round(conn.execute(query).scalar(), 2)


def _get_all_entries():
    query = text("""
        SELECT
            je.id,
            je.date,
            je.description,
            je.account_id AS account,
            je.debit,
            je.credit,
            COALESCE(p.name, '—') AS partner
        FROM journal_entries je
        LEFT JOIN partners p ON je.partner_id = p.id
        ORDER BY je.date DESC, je.id DESC
    """)
    with engine.connect() as conn:
        df = pd.read_sql_query(query, conn)
    if not df.empty:
        df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d %H:%M")
        df["debit"] = df["debit"].apply(lambda x: f"{x:,.2f}" if x > 0 else "")
        df["credit"] = df["credit"].apply(lambda x: f"{x:,.2f}" if x > 0 else "")
    return df