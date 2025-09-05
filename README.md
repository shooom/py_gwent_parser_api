# Gwent Cards & Decks API

FastAPI service demonstrating clean architecture with domains for Cards and Decks, Pydantic schemas, dependency injection, and a thin API layer. Includes a simple in-memory repository and a client abstraction for fetching external data.

## Features
- Cards domain
  - GET /cards/{card_id}: Get a card by id from local repository or source.
  - GET /cards/{card_id}/original: Fetch original Gwent card from external API.
  - POST /cards/refresh: Refresh and cache all cards from Gwent API grouped by availability; returns summary.
- Decks domain
  - POST /decks/import: Import a deck by external guide_id and normalize to DeckModel.
  - POST /decks: Create a deck manually with validation.
  - GET /decks/{deck_id}: Retrieve a deck by id.
  - GET /decks/{deck_id}/view: Retrieve a deck view materialized with full card objects.
- Dependency Injection
  - DI via FastAPI Depends and factory functions in src/app/api/dependencies.py; shared GwentClient is cached with lru_cache.
- Error handling
  - Domain-specific exceptions mapped to HTTP (400, 404) in app.main.
- Logging configured via dictConfig.

## Requirements
- Python 3.10+
- pip

Install dependencies:
- pip install -r requirements.txt

## Run locally
From project root:
- uvicorn app.main:app --reload --app-dir src

Alternative:
- python -m uvicorn app.main:app --reload --app-dir src

Open API docs after starting the server:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Testing
Run tests with pytest from project root:
- pytest -q

## Project structure
- src/
  - app/
    - main.py                # app factory, router inclusion, exception handlers
    - api/
      - routes.py            # aggregates versioned routers
      - dependencies.py      # DI providers (services and client)
      - v1/endpoints/        # route handlers
        - cards.py
        - decks.py
    - clients/
      - gwent_client.py      # external API client abstraction
    - core/
      - config.py            # configuration helpers
      - exceptions.py        # domain errors
    - domains/
      - cards/
        - model.py, schemas.py, service.py, repository.py, mapping.py, category_service.py, category_repository.py
      - decks/
        - model.py, schemas.py, service.py, repository.py, validator.py
    - enums/
      - filter_enums.py
- data/
  - card_response.json, deck_example.json
- tests/
  - test_deck_service_create.py

## Usage examples
- GET /cards/1
- GET /cards/1/original
- POST /cards/refresh
- POST /decks with JSON body DeckModel
- POST /decks/import with body {"guide_id": 123}
- GET /decks/1/view
