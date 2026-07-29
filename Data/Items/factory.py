import json
from pathlib import Path
from typing import Any, ClassVar

from Data.Items.armor import Armor, ArmorType, EquipmentSlot
from Data.Items.item import Item
from Data.Items.weapon import DamageType, Weapon, WeaponType


# ─── Custom Exceptions ──────────────────────────────────────────────
class ItemFactoryError(Exception):
    """Base exception for all item factory errors."""


class ItemDataError(ItemFactoryError):
    """Raised when the JSON file is missing, malformed, or structurally invalid."""


class ItemNotFoundError(ItemFactoryError):
    """Raised when you request an item ID that doesn't exist in the registry."""


class ItemBuildError(ItemFactoryError):
    """Raised when an item's data is valid JSON but can't be turned into a Python object."""


# ─── Factory ────────────────────────────────────────────────────────
class ItemFactory:
    _registry: ClassVar[dict[str, dict[str, Any]]] = {}

    @classmethod
    def load_from_json(cls, filepath: str | None = None) -> None:
        """Load all item definitions from JSON into memory. Call once at startup."""
        # Resolve path relative to this file if none provided
        path = Path(filepath) if filepath else Path(__file__).parent / "items.json"

        # ── File I/O safety ───────────────────────────────────────
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            raise ItemDataError(f"Item data file not found: {path.resolve()}")
        except json.JSONDecodeError as e:
            raise ItemDataError(f"Malformed JSON in {path}: {e}")
        except PermissionError:
            raise ItemDataError(f"Permission denied reading: {path}")

        # ── Structure validation ───────────────────────────────────
        if not isinstance(data, dict):
            raise ItemDataError("JSON root must be an object (e.g., {'weapons': {...}})")

        cls._registry.clear()

        for category, items in data.items():
            if not isinstance(items, dict):
                raise ItemDataError(f"Category '{category}' must be an object of items")

            for item_id, item_data in items.items():
                if not isinstance(item_data, dict):
                    raise ItemDataError(
                        f"Item '{item_id}' in '{category}' must be an object, not {type(item_data).__name__}"
                    )

                if item_id in cls._registry:
                    raise ItemDataError(f"Duplicate item ID '{item_id}' in '{category}'")

                cls._registry[item_id] = item_data

    @classmethod
    def create(cls, item_id: str) -> Item:
        """Create an item instance by its JSON ID."""
        # ── Input validation ────────────────────────────────────────
        if not isinstance(item_id, str):
            raise ItemNotFoundError(f"Item ID must be a string, got {type(item_id).__name__}")
        if not item_id.strip():
            raise ItemNotFoundError("Item ID cannot be empty")

        if not cls._registry:
            raise ItemDataError("Factory not loaded. Call ItemFactory.load_from_json() first.")

        if item_id not in cls._registry:
            raise ItemNotFoundError(f"Unknown item ID: '{item_id}'")

        data = cls._registry[item_id].copy()

        # ── Build the correct subclass ──────────────────────────────
        item_type = cls._detect_type(data)

        try:
            if item_type == "weapon":
                return cls._build_weapon(item_id, data)
            elif item_type == "armor":
                return cls._build_armor(item_id, data)
            else:
                raise ItemBuildError(f"Unhandled item type '{item_type}' for '{item_id}'")
        except (ItemBuildError, ItemDataError):
            raise  # Re-raise our own exceptions as-is
        except TypeError as e:
            raise ItemBuildError(f"Type mismatch constructing '{item_id}': {e}")

    @classmethod
    def _detect_type(cls, data: dict) -> str:
        """Guess the item type from its fields."""
        if not isinstance(data, dict):
            raise ItemBuildError("Item data must be a dictionary")

        if "weapon_type" in data:
            return "weapon"
        if "armor_type" in data:
            return "armor"

        raise ItemBuildError(
            "Cannot determine item type: missing 'weapon_type' or 'armor_type'"
        )

    @classmethod
    def _str_to_enum(cls, enum_class, raw_value: Any, field_name: str, item_id: str):
        """Safely convert a JSON string into an Enum member."""
        if not isinstance(raw_value, str):
            raise ItemBuildError(
                f"'{field_name}' for '{item_id}' must be a string, got {type(raw_value).__name__}"
            )

        search = raw_value.upper()

        # 1. Match by member name (e.g., 'SWORD')
        try:
            return enum_class[search]
        except KeyError:
            pass

        # 2. Match by value (e.g., 'sword')
        for member in enum_class:
            if isinstance(member.value, str) and member.value.upper() == search:
                return member

        valid = [m.name for m in enum_class]
        raise ItemBuildError(
            f"Invalid '{field_name}' value '{raw_value}' for '{item_id}'. "
            f"Valid: {valid}"
        )

    @classmethod
    def _build_weapon(cls, item_id: str, data: dict) -> Weapon:
        """Validate fields and construct a Weapon."""
        required = ["name", "weapon_type", "damage", "damage_type", "attack_speed"]
        for field in required:
            if field not in data:
                raise ItemBuildError(f"Missing field '{field}' for weapon '{item_id}'")

        try:
            data["weapon_type"] = cls._str_to_enum(
                WeaponType, data["weapon_type"], "weapon_type", item_id
            )
            data["damage_type"] = cls._str_to_enum(
                DamageType, data["damage_type"], "damage_type", item_id
            )
            return Weapon(**data)
        except TypeError as e:
            raise ItemBuildError(f"Bad weapon constructor args for '{item_id}': {e}")

    @classmethod
    def _build_armor(cls, item_id: str, data: dict) -> Armor:
        """Validate fields and construct an Armor piece."""
        required = ["name", "armor_type", "slot", "defense", "weight"]
        for field in required:
            if field not in data:
                raise ItemBuildError(f"Missing field '{field}' for armor '{item_id}'")

        try:
            data["armor_type"] = cls._str_to_enum(
                ArmorType, data["armor_type"], "armor_type", item_id
            )
            data["slot"] = cls._str_to_enum(
                EquipmentSlot, data["slot"], "slot", item_id
            )
            return Armor(**data)
        except TypeError as e:
            raise ItemBuildError(f"Bad armor constructor args for '{item_id}': {e}")

    @classmethod
    def get_all_ids(cls) -> list[str]:
        if not cls._registry:
            raise ItemDataError("Factory not loaded yet")
        return list(cls._registry.keys())