from sqlalchemy import Column, String, Numeric, DateTime, Enum
import datetime
from app.database import Base
from app.schemas.enums import CardStatus

class CreditCard(Base):
    __tablename__ = "credit_cards"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    masked_number = Column(String, nullable=False)
    holder_name = Column(String, nullable=False)
    expiry_date = Column(DateTime, nullable=False)
    credit_limit = Column(Numeric(precision=18, scale=4), nullable=False)
    current_balance = Column(Numeric(precision=18, scale=4), default=0)
    brand = Column(String, nullable=False)
    status = Column(Enum(CardStatus), default=CardStatus.active)
