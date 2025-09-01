from fastapi import FastAPI
import uvicorn
import httpx

app = FastAPI()

# "build/cards/cards.csv"
# "www.playgwent.com"
# "/en/decks/builder/api/search"

@app.get("/home",  summary="Main entrypoint")
def root():
    return {"msg": "Hello World from FastAPI"}
@app.get("/cards/{card_id}/original", summary="Get original Gwent card by id")
def get_orignal_card_by_id(card_id: int):
    params = {"id": card_id}
    response = httpx.get("https://www.playgwent.com/en/decks/builder/api/search", params=params)
    return response.json()

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)