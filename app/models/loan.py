from sqlalchemy import Column, String, Numeric, DateTime, Integer, Enum
import datetime
from app.database import Base
from app.schemas.enums import LoanStatus

class Loan(Base):
    __tablename__ = "loans"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    principal_amount = Column(Numeric(precision=18, scale=4), nullable=False)
    annual_interest_rate = Column(Numeric(precision=18, scale=4), nullable=False)
    term_months = Column(Integer, nullable=False)
    monthly_payment = Column(Numeric(precision=18, scale=4), nullable=False)
    start_date = Column(DateTime, default=datetime.datetime.utcnow)
    status = Column(Enum(LoanStatus), default=LoanStatus.active)
