import logging
from typing import Dict

from src.app.domains.cards.category_repository import category_repository
from src.app.domains.cards.schemas import CardSource

logger = logging.getLogger(__name__)


def fill_categories(source_card: CardSource) -> None:
    """Persist categories from CardSource into repository for later resolution."""
    if not source_card.category_names:
        return

    category_nums = source_card.category_names
    categories = source_card.translations["en"].categories

    category_dict: Dict[int, str] = dict(zip(category_nums, categories))
    category_repository.put_bulk(category_dict)
    logger.info(category_repository.all())
