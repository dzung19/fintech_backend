from pydantic import BaseModel, ConfigDict, field_serializer
from decimal import Decimal
from datetime import datetime
from .enums import CardStatus

class CreditCardBase(BaseModel):
    id: str
    masked_number: str
    holder_name: str
    expiry_date: datetime
    credit_limit: Decimal
    current_balance: Decimal
    brand: str
    status: CardStatus

    model_config = ConfigDict(from_attributes=True)

    @field_serializer('credit_limit', 'current_balance')
    def serialize_decimal(self, amount: Decimal, _info):
        return str(amount)

class CreditCardResponse(CreditCardBase):
    pass
