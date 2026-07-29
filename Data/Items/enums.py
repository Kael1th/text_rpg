from enum import Enum, auto


# --- Shared Enums ---
class DamageType(Enum):
    SLASHING = auto()
    PIERCING = auto()
    BLUNT = auto()
    MAGIC = auto()

class WeaponType(Enum):
    LONGSWORD = "longsword"
    GREATSWORD = "greatsword"
    SHORTSWORD = "shortsword"
    DAGGER = "dagger"
    AXE = "axe"
    KATANA = "katana"
    CLUB = "club"

class ArmorType(Enum):
    LIGHT = "light"
    MEDIUM = "medium"
    HEAVY = "heavy"

class EquipmentSlot(Enum):
    HEAD = "head"
    CHEST = "chest"
    LEGS = "legs"
    FEET = "feet"
    HANDS = "hands"