"""
Sidebar navigation for the Streamlit app.
Renders the menu and routes to the correct page.
"""

import streamlit as st


def render_sidebar():
    """Render the sidebar and route to the selected page."""
    st.sidebar.title("📊 Minimal Accounting")
    st.sidebar.markdown("---")

    page = st.sidebar.radio(
        "Navigation",
        [
            "📝 Journal",
            "📈 Profit & Loss",
            "👤 Partner Ledger",
        ],
    )

    st.sidebar.markdown("---")
    st.sidebar.caption("Fixed Chart of Accounts:")
    st.sidebar.caption("1000 — Cash")
    st.sidebar.caption("1100 — Accounts Receivable")
    st.sidebar.caption("2000 — Accounts Payable")
    st.sidebar.caption("4000 — Revenue")
    st.sidebar.caption("5000 — Expense")

    # Route to the correct page
    if page == "📝 Journal":
        from ui.pages.journal import show_journal
        show_journal()
    elif page == "📈 Profit & Loss":
        from ui.pages.profit_loss import show_profit_loss
        show_profit_loss()
    elif page == "👤 Partner Ledger":
        from ui.pages.partner_ledger import show_partner_ledger
        show_partner_ledger()