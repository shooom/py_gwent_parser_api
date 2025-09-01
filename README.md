
Run locally (from project root):
- uvicorn app.main:app --reload --app-dir src

Alternative:
- python -m uvicorn app.main:app --reload --app-dir src

Structure:
- src/
  - app/
    - main.py           # app factory and router inclusion
    - api/
      - routes.py       # aggregates versioned routers
      - v1/endpoints/   # route handlers
        - cards.py
    - schemas/          # pydantic models
      - cards.py
    - services/         # business logic
      - cards_service.py
    - clients/          # external API clients
      - gwent_client.py
    - core/             # config and other core bits
      - config.py
- data/                 # local data samples

Example endpoint:
GET /cards/{card_id}/original