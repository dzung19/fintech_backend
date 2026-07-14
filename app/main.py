from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import wallets, cards, loans, auth
app = FastAPI(
    title="FinTech Backend API",
    description="Backend API for the FinTech Flutter application",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(wallets.router)
app.include_router(cards.router)
app.include_router(loans.router)
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "FinTech Backend API is running."}
