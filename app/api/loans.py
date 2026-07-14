from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
import uuid
import datetime
from decimal import Decimal

from app.database import get_db
from app.models.loan import Loan
from app.schemas.loan import LoanResponse
from app.schemas.enums import LoanStatus

router = APIRouter(prefix="/loans", tags=["loans"])

def get_current_user_id() -> str:
    return "user-123"

@router.get("", response_model=List[LoanResponse])
async def get_loans(db: AsyncSession = Depends(get_db), user_id: str = Depends(get_current_user_id)):
    result = await db.execute(select(Loan).where(Loan.user_id == user_id))
    loans = result.scalars().all()
    if not loans:
        mock_loan = Loan(
            id=str(uuid.uuid4()),
            user_id=user_id,
            principal_amount=Decimal("10000.00"),
            annual_interest_rate=Decimal("0.05"),
            term_months=12,
            monthly_payment=Decimal("856.07"),
            start_date=datetime.datetime.utcnow(),
            status=LoanStatus.active
        )
        db.add(mock_loan)
        await db.commit()
        await db.refresh(mock_loan)
        return [mock_loan]
    return list(loans)

@router.get("/{loan_id}", response_model=LoanResponse)
async def get_loan(loan_id: str, db: AsyncSession = Depends(get_db), user_id: str = Depends(get_current_user_id)):
    result = await db.execute(select(Loan).where(Loan.id == loan_id, Loan.user_id == user_id))
    loan = result.scalars().first()
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
    return loan
