import pytest
from unittest.mock import MagicMock

from src.app.core.exceptions import DeckModelValidationError
from src.app.domains.decks.model import DeckModel
from src.app.domains.decks.service import DeckService
from src.app.enums.filter_enums import Faction
from src.app.domains.cards.model import CardModel, TranslationEmbeddedModel


def _make_valid_deck():
    return DeckModel(
        id=None,
        name="My Deck",
        faction=Faction.NORTHERN_REALMS.gwent_name,
        leader_id=100,
        stratagem_id=200,
        card_ids=list(range(1, 26)),
    )


def _make_card(*, id: int, type_: str, faction: str, provisions: int = 1, name: str | None = None):
    return CardModel(
        crafting_cost=0,
        keywords=[],
        provisions_cost=provisions,
        availability="Base Set",
        categories=[],
        primary_category="bronze",
        type=type_,
        secondary_factions=[],
        armour=0,
        translations={
            "en": TranslationEmbeddedModel(tooltip="", fluff=""),
        },
        card_group="bronze",
        faction=faction,
        name=name or f"{type_}-{id}",
        id=id,
        power=0,
        rarity="common",
        connected_cards={},
    )


class TestDeckServiceCreate:
    def setup_method(self):
        # Mocks for dependencies
        self.card_service = MagicMock()
        self.deck_repo = MagicMock()
        # Service under test
        self.sut = DeckService(deck_repo=self.deck_repo, card_service=self.card_service)
        # Replace validator with a mock to isolate create() behavior
        self.sut._validator = MagicMock()

    # Positive case
    def test_create_success(self):
        deck = _make_valid_deck()

        leader = _make_card(id=deck.leader_id, type_="leader", faction=deck.faction)
        stratagem = _make_card(id=deck.stratagem_id, type_="tactic", faction=deck.faction)
        cards = [_make_card(id=i, type_="unit", faction=deck.faction) for i in deck.card_ids]

        # CardService interactions
        self.card_service.get_card_by_id.side_effect = [leader, stratagem]
        self.card_service.get_cards_by_ids.return_value = cards

        # Repository returns saved model (simulate assigned id)
        saved_deck = deck.model_copy(update={"id": 1})
        self.deck_repo.put.return_value = saved_deck

        result = self.sut.create(deck)

        # Assertions
        assert result == saved_deck
        self.sut._validator.validate_view.assert_called_once()
        self.deck_repo.put.assert_called_once_with(deck)

    # Negative case 1: empty faction
    def test_create_raises_when_faction_empty(self):
        deck = _make_valid_deck().model_copy(update={"faction": ""})

        with pytest.raises(DeckModelValidationError) as exc:
            self.sut.create(deck)
        assert "faction must be provided" in str(exc.value)

        # ensure no downstream calls
        self.sut._validator.validate_view.assert_not_called()
        self.deck_repo.put.assert_not_called()

    # Negative case 2: invalid faction name not in enum
    def test_create_raises_when_faction_invalid(self):
        deck = _make_valid_deck().model_copy(update={"faction": "some invalid faction"})

        with pytest.raises(DeckModelValidationError) as exc:
            self.sut.create(deck)
        assert "faction must be one of" in str(exc.value)

        self.sut._validator.validate_view.assert_not_called()
        self.deck_repo.put.assert_not_called()

    # Negative case 3: validator rejects deck view
    def test_create_raises_when_validator_fails(self):
        deck = _make_valid_deck()

        leader = _make_card(id=deck.leader_id, type_="leader", faction=deck.faction)
        stratagem = _make_card(id=deck.stratagem_id, type_="tactic", faction=deck.faction)
        cards = [_make_card(id=i, type_="unit", faction=deck.faction) for i in deck.card_ids]

        self.card_service.get_card_by_id.side_effect = [leader, stratagem]
        self.card_service.get_cards_by_ids.return_value = cards

        self.sut._validator.validate_view.side_effect = DeckModelValidationError("invalid deck")

        with pytest.raises(DeckModelValidationError):
            self.sut.create(deck)

        self.deck_repo.put.assert_not_called()
