from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
import uuid
import datetime
from decimal import Decimal

from app.database import get_db
from app.models.wallet import Wallet, Transaction, TransactionType, TransactionStatus
from app.schemas.wallet import WalletResponse, TransactionResponse

router = APIRouter(prefix="/wallets", tags=["wallets"])

# Mock authenticated user ID for now
def get_current_user_id() -> str:
    return "user-123"

@router.get("", response_model=List[WalletResponse])
async def get_wallets(db: AsyncSession = Depends(get_db), user_id: str = Depends(get_current_user_id)):
    result = await db.execute(select(Wallet).where(Wallet.user_id == user_id))
    wallets = result.scalars().all()
    if not wallets:
        # Create a default wallet if none exists
        default_wallet = Wallet(
            id=str(uuid.uuid4()),
            user_id=user_id,
            balance=Decimal("1000.0000"),
            currency="USD",
            name="Primary Wallet"
        )
        db.add(default_wallet)
        await db.commit()
        await db.refresh(default_wallet)
        return [default_wallet]
    return list(wallets)

@router.get("/{wallet_id}", response_model=WalletResponse)
async def get_wallet(wallet_id: str, db: AsyncSession = Depends(get_db), user_id: str = Depends(get_current_user_id)):
    result = await db.execute(select(Wallet).where(Wallet.id == wallet_id, Wallet.user_id == user_id))
    wallet = result.scalars().first()
    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")
    return wallet

@router.get("/{wallet_id}/transactions", response_model=List[TransactionResponse])
async def get_wallet_transactions(wallet_id: str, db: AsyncSession = Depends(get_db), user_id: str = Depends(get_current_user_id)):
    # Verify wallet exists and belongs to user
    await get_wallet(wallet_id, db, user_id)
    
    result = await db.execute(
        select(Transaction)
        .where(Transaction.wallet_id == wallet_id)
        .order_by(Transaction.timestamp.desc())
    )
    transactions = result.scalars().all()
    
    if not transactions:
        # Generate some mock transactions
        mock_tx = Transaction(
            id=str(uuid.uuid4()),
            wallet_id=wallet_id,
            amount=Decimal("500.0000"),
            type=TransactionType.credit,
            description="Initial Deposit",
            balance_after=Decimal("1000.0000")
        )
        db.add(mock_tx)
        await db.commit()
        await db.refresh(mock_tx)
        return [mock_tx]

    return list(transactions)
