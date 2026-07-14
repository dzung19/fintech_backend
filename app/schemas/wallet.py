from pydantic import BaseModel, ConfigDict, Field, field_serializer
from decimal import Decimal
from datetime import datetime
from typing import Optional, List
from .enums import TransactionType, TransactionStatus

class TransactionBase(BaseModel):
    id: str
    wallet_id: str
    amount: Decimal
    type: TransactionType
    status: TransactionStatus
    description: str
    balance_after: Decimal
    timestamp: datetime
    reference_id: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

    @field_serializer('amount', 'balance_after')
    def serialize_decimal(self, amount: Decimal, _info):
        return str(amount)

class WalletBase(BaseModel):
    id: str
    user_id: str
    balance: Decimal
    currency: str
    name: str
    created_at: datetime
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

    @field_serializer('balance')
    def serialize_decimal(self, balance: Decimal, _info):
        return str(balance)

class WalletResponse(WalletBase):
    pass

class TransactionResponse(TransactionBase):
    pass
