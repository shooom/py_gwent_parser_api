from typing import Dict

from src.app.domains.cards.model import CardModel, TranslationEmbeddedModel
from src.app.domains.cards.schemas import CardSource
from src.app.enums.filter_enums import RarityEnum, CardGroupEnum, Faction, CardType, Availability

from src.app.domains.cards.category_repository import category_repository


def _safe_enum_name(enum_cls, number: int) -> str:
    try:
        return enum_cls.from_number(number).gwent_name
    except Exception:
        return str(number)


def resolve_primary_category(source_card: CardSource) -> str:
    """Resolve the primary category using repository."""
    if source_card.primary_category_id is None:
        return ""
    return category_repository.get(source_card.primary_category_id)


def map_card_source_to_model(source_card: CardSource) -> CardModel:
    """Pure mapping from CardSource to CardModel, relies on category_repository only to resolve primary_category name."""
    categories: list[str] = source_card.translations["en"].categories or []
    primary_category = resolve_primary_category(source_card)

    translations: Dict[str, TranslationEmbeddedModel] = {}
    for lang, entry in source_card.translations.items():
        translations[lang] = TranslationEmbeddedModel(
            tooltip=entry.tooltip or "",
            fluff=entry.fluff or "",
        )

    connected: Dict[int, str] = {}
    for cc in source_card.connected_cards or []:
        c_id = cc.source.id
        name = cc.source.translations["en"].name
        connected[c_id] = name

    model = CardModel(
        crafting_cost=source_card.crafting_cost,
        keywords=list(source_card.keywords or []),
        provisions_cost=source_card.provisions_cost,
        availability=_safe_enum_name(Availability, source_card.availability),
        categories=categories,
        primary_category=primary_category,
        type=_safe_enum_name(CardType, source_card.type),
        secondary_factions=[_safe_enum_name(Faction, f) for f in (source_card.secondary_factions or [])],
        armour=source_card.armour,
        translations=translations,
        card_group=_safe_enum_name(CardGroupEnum, source_card.card_group),
        faction=_safe_enum_name(Faction, source_card.faction),
        name=source_card.name,
        id=source_card.id,
        power=source_card.power,
        rarity=_safe_enum_name(RarityEnum, source_card.rarity),
        connected_cards=connected,
    )
    return model
