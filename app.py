"""
Minimal Accounting Web App — Entry Point.
Launches the Streamlit application.
"""

import streamlit as st
from database.connection import init_db
from ui.sidebar import render_sidebar


def main():
    """Initialize the database, set up the page, and render the sidebar."""
    # Page config must be the first Streamlit command
    st.set_page_config(
        page_title="Minimal Accounting",
        page_icon="📊",
        layout="wide",
    )

    # Initialize database (creates tables + seeds partners on first run)
    init_db()

    # Render sidebar navigation
    render_sidebar()


if __name__ == "__main__":
    main()