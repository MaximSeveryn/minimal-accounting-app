"""
SQLAlchemy ORM models for the accounting system.
Two tables: Partner and JournalEntry.
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database.connection import Base


class Partner(Base):
    """
    Represents a customer or vendor.
    """
    __tablename__ = "partners"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    type = Column(String, nullable=False)  # "customer" or "vendor"

    # Relationship: one partner has many journal entries
    entries = relationship("JournalEntry", back_populates="partner")

    def __repr__(self):
        return f"<Partner(id={self.id}, name='{self.name}', type='{self.type}')>"


class JournalEntry(Base):
    """
    Represents a single journal entry line (double-entry bookkeeping).
    Every business transaction creates two lines: one debit, one credit.
    """
    __tablename__ = "journal_entries"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime(timezone=True), server_default=func.now())
    description = Column(String, nullable=False)

    # Optional link to a partner (NULL for internal operations)
    partner_id = Column(Integer, ForeignKey("partners.id"), nullable=True)
    partner = relationship("Partner", back_populates="entries")

    # Debit and credit amounts (one is always 0.0)
    debit = Column(Float, default=0.0)
    credit = Column(Float, default=0.0)

    # Account ID from the chart of accounts
    account_id = Column(String, nullable=False)  # "1000", "1100", "2000", "4000", "5000"

    def __repr__(self):
        return (
            f"<JournalEntry(id={self.id}, account={self.account_id}, "
            f"debit={self.debit}, credit={self.credit})>"
        )