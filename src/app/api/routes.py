from fastapi import APIRouter

from src.app.api.v1.endpoints.cards import router as cards_router
from src.app.api.v1.endpoints.decks import router as decks_router

api_router = APIRouter()
api_router.include_router(cards_router, prefix="/cards", tags=["Cards"]) 
api_router.include_router(decks_router, prefix="/decks", tags=["Decks"])