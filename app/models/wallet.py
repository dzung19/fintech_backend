from sqlalchemy import Column, String, Numeric, Boolean, DateTime, ForeignKey, Integer, Enum
from sqlalchemy.orm import relationship
import datetime
from app.database import Base
import enum

class TransactionType(str, enum.Enum):
    credit = "credit"
    debit = "debit"

class TransactionStatus(str, enum.Enum):
    pending = "pending"
    completed = "completed"
    failed = "failed"
    reversed = "reversed"

class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    balance = Column(Numeric(precision=18, scale=4), default=0)
    currency = Column(String, default="USD")
    name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    is_active = Column(Boolean, default=True)

    transactions = relationship("Transaction", back_populates="wallet")

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(String, primary_key=True, index=True)
    wallet_id = Column(String, ForeignKey("wallets.id"), nullable=False)
    amount = Column(Numeric(precision=18, scale=4), nullable=False)
    type = Column(Enum(TransactionType), nullable=False)
    status = Column(Enum(TransactionStatus), default=TransactionStatus.completed)
    description = Column(String, nullable=False)
    balance_after = Column(Numeric(precision=18, scale=4), nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    reference_id = Column(String, nullable=True)

    wallet = relationship("Wallet", back_populates="transactions")
