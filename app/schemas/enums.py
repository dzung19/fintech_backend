from enum import Enum

class TransactionType(str, Enum):
    credit = "credit"
    debit = "debit"

class TransactionStatus(str, Enum):
    pending = "pending"
    completed = "completed"
    failed = "failed"
    reversed = "reversed"

class CardStatus(str, Enum):
    active = "active"
    blocked = "blocked"
    expired = "expired"
    pending_activation = "pending_activation"

class LoanStatus(str, Enum):
    active = "active"
    pending_approval = "pending_approval"
    paid_off = "paid_off"
    defaulted = "defaulted"
