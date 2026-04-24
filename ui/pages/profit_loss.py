"""
Profit & Loss report page.
Displays a simplified income statement.
"""

import streamlit as st
from logic.reports import get_profit_loss


def show_profit_loss():
    """Render the Profit & Loss report."""
    st.header("📈 Profit & Loss")

    df = get_profit_loss()

    # ─── Styled metrics ───────────────────────────────────────────
    revenue = df.loc[df["Line"] == "Revenue", "Amount"].values[0]
    expenses = df.loc[df["Line"] == "Expenses", "Amount"].values[0]
    net = df.loc[df["Line"] == "Net Profit / (Loss)", "Amount"].values[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Revenue", f"{revenue:,.2f}", delta=None)
    col2.metric("Expenses", f"{expenses:,.2f}", delta=None)
    col3.metric(
        "Net Profit / (Loss)",
        f"{net:,.2f}",
        delta=f"{'Profit' if net >= 0 else 'Loss'}",
        delta_color="normal" if net >= 0 else "inverse",
    )

    st.markdown("---")

    # ─── P&L Table ────────────────────────────────────────────────
    st.subheader("P&L Statement")
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

    # ─── Explanation ──────────────────────────────────────────────
    with st.expander("How is this calculated?"):
        st.markdown("""
        **Revenue** = Sum of credit on account `4000` − Sum of debit on account `4000`  
        **Expenses** = Sum of debit on account `5000` − Sum of credit on account `5000`  
        **Net Profit** = Revenue − Expenses
        
        > This is a simplified cash-based P&L.  
        > Revenue is recognized when an invoice is issued (not when cash is received).  
        > Expenses are recognized when a bill is recorded (not when cash is paid).
        """)