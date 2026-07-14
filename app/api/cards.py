from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
import uuid
import datetime
from decimal import Decimal

from app.database import get_db
from app.models.card import CreditCard
from app.schemas.card import CreditCardResponse
from app.schemas.enums import CardStatus

router = APIRouter(prefix="/cards", tags=["cards"])

def get_current_user_id() -> str:
    return "user-123"

@router.get("", response_model=List[CreditCardResponse])
async def get_cards(db: AsyncSession = Depends(get_db), user_id: str = Depends(get_current_user_id)):
    result = await db.execute(select(CreditCard).where(CreditCard.user_id == user_id))
    cards = result.scalars().all()
    if not cards:
        # Generate default card for testing
        mock_card = CreditCard(
            id=str(uuid.uuid4()),
            user_id=user_id,
            masked_number="****-****-****-4242",
            holder_name="Test User",
            expiry_date=datetime.datetime.utcnow() + datetime.timedelta(days=365*3),
            credit_limit=Decimal("5000.00"),
            current_balance=Decimal("150.75"),
            brand="Visa",
            status=CardStatus.active
        )
        db.add(mock_card)
        await db.commit()
        await db.refresh(mock_card)
        return [mock_card]
    return list(cards)

@router.get("/{card_id}", response_model=CreditCardResponse)
async def get_card(card_id: str, db: AsyncSession = Depends(get_db), user_id: str = Depends(get_current_user_id)):
    result = await db.execute(select(CreditCard).where(CreditCard.id == card_id, CreditCard.user_id == user_id))
    card = result.scalars().first()
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    return card
