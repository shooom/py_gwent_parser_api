from enum import Enum


class GwentEnumMixin:
    def __init__(self, gwent_number: int, gwent_name: str):
        self._gwent_number = gwent_number
        self._gwent_name = gwent_name

    @property
    def gwent_number(self) -> int:
        return self._gwent_number

    @property
    def gwent_name(self) -> str:
        return self._gwent_name

    @classmethod
    def from_number(cls, number: int):
        for member in cls:
            if member.gwent_number == number:
                return member
        raise ValueError(f"No {cls.__name__} with gwent_number={number}")


class RarityEnum(GwentEnumMixin, Enum):
    COMMON = (5, "common")
    RARE = (15, "rare")
    EPIC = (20, "epic")
    LEGENDARY = (25, "legendary")


class CardGroupEnum(GwentEnumMixin, Enum):
    BRONZE = (1, "bronze")
    GOLD = (3, "gold")
    LEADER = (5, "leader")


class Faction(GwentEnumMixin, Enum):
    NEUTRAL = (0, "neutral")
    MONSTERS = (1, "monsters")
    NILFGAARD = (2, "nilfgaard")
    NORTHERN_REALMS = (3, "northern realms")
    SCOIATAEL = (4, "scoiatael")
    SKELLIGE = (5, "skellige")
    SYNDICATE = (6, "syndicate")


class CardType(GwentEnumMixin, Enum):
    LEADER = (1, "leader")
    SPECIAL = (2, "special")
    UNIT = (4, "unit")
    ARTIFACT = (8, "artifact")
    TACTIC = (16, "tactic")


class Availability(GwentEnumMixin, Enum):
    VANILLA = (0, "Vanilla")
    BASE_SET = (1, "Base Set")
    THRONEBREAKER = (3, "Thronebreaker")
    STARTER_SET = (10, "Starter Set")
    CRIMSON_CURSE = (11, "Crimson Curse")
    NOVIGRAD = (12, "Novigrad")
    IRON_JUDGEMENT = (13, "Iron Judgement")
    MERCHANTS_OF_OFIR = (14, "Merchants of Ofir")
    MASTER_MIRROR = (15, "Master Mirror")
    WAY_OF_THE_WITCHER = (16, "Way of the Witcher")
    PRICE_OF_POWER = (17, "Price of Power")
    SACRED_AND_PROFANE = (18, "Sacred and Profane")
    CLAW_AND_DAGGER = (19, "Claw and Dagger")


class DeckRules(Enum):
    MIN_CARDS = 25
    MIN_UNITS = 13
    # Originally each deck has max 150 provision + provision from that leader. But for now we set it to 170.
    MAX_PROVISIONS = 170

