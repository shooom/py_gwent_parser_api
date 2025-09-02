from fastapi import APIRouter

from src.app.api.v1.endpoints import cards, decks

api_router = APIRouter()
api_router.include_router(cards.router, prefix="/cards", tags=["Cards"]) 
api_router.include_router(decks.router, prefix="/decks", tags=["Decks"])