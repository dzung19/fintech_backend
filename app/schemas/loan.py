from pydantic import BaseModel, ConfigDict, field_serializer
from decimal import Decimal
from datetime import datetime
from .enums import LoanStatus

class LoanBase(BaseModel):
    id: str
    principal_amount: Decimal
    annual_interest_rate: Decimal
    term_months: int
    monthly_payment: Decimal
    start_date: datetime
    status: LoanStatus

    model_config = ConfigDict(from_attributes=True)

    @field_serializer('principal_amount', 'annual_interest_rate', 'monthly_payment')
    def serialize_decimal(self, amount: Decimal, _info):
        return str(amount)

class LoanResponse(LoanBase):
    pass
