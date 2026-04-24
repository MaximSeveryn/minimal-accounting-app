"""
Partner Ledger page — view all transactions and balance for a specific partner.
"""

import streamlit as st
from database.connection import SessionLocal
from database.models import Partner
from logic.reports import get_partner_ledger


def show_partner_ledger():
    """Render the Partner Ledger view."""
    st.header("👤 Partner Ledger")

    # ─── Partner selection ────────────────────────────────────────
    db = SessionLocal()
    try:
        partners = db.query(Partner).order_by(Partner.type, Partner.name).all()
    finally:
        db.close()

    if not partners:
        st.warning("No partners found. Seed the database first.")
        return

    # Group partners by type for better UX
    customers = [p for p in partners if p.type == "customer"]
    vendors = [p for p in partners if p.type == "vendor"]

    partner_type_filter = st.radio(
        "Filter by type",
        ["All", "Customers", "Vendors"],
        horizontal=True,
    )

    if partner_type_filter == "Customers":
        filtered = customers
    elif partner_type_filter == "Vendors":
        filtered = vendors
    else:
        filtered = partners

    options = {f"{p.name} ({p.type})": p for p in filtered}
    selected_label = st.selectbox("Select Partner", list(options.keys()))
    selected_partner = options[selected_label]

    st.markdown("---")

    # ─── Partner ledger table ─────────────────────────────────────
    df, balance = get_partner_ledger(selected_partner.id)

    col1, col2 = st.columns(2)
    with col1:
        label = "Customer Owes Us" if selected_partner.type == "customer" else "We Owe Vendor"
        st.metric(
            label=label,
            value=f"{abs(balance):,.2f}",
            delta=None,
        )
    with col2:
        st.metric(
            label="Partner Type",
            value=selected_partner.type.capitalize(),
        )

    st.markdown("---")

    if df.empty:
        st.info(f"No transactions with {selected_partner.name} yet.")
    else:
        # Display columns (hide internal ones)
        display_df = df[["date", "description", "Account", "debit", "credit", "balance"]].copy()
        display_df["debit"] = display_df["debit"].apply(lambda x: f"{x:,.2f}" if x > 0 else "")
        display_df["credit"] = display_df["credit"].apply(lambda x: f"{x:,.2f}" if x > 0 else "")
        display_df["balance"] = display_df["balance"].apply(lambda x: f"{x:,.2f}")

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
        )

    # ─── Explanation ──────────────────────────────────────────────
    with st.expander("How is the balance calculated?"):
        st.markdown("""
        **For Customers (Accounts Receivable):**
        - When an invoice is issued (`1100` debited) → balance increases (they owe more)
        - When a payment is received (`1100` credited) → balance decreases

        **For Vendors (Accounts Payable):**
        - When a bill is received (`2000` credited) → balance increases (we owe more)
        - When a payment is made (`2000` debited) → balance decreases

        > Positive balance for customers = they owe us money.  
        > Positive balance for vendors = we owe them money.
        """)