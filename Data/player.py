from Data.inventory import Inventory
from Data.Items.armor import Armor
from Data.Items.weapon import Weapon
from Data.stats import Stats


class Player:
    def __init__(self, name: str) -> None:
        self.name = name
        self.inventory = Inventory()
        self.stats = Stats()

        self.equipped_weapon: Weapon | None = None
        self.equipped_armor: dict[str, Armor | None] = {
            "head": None,
            "chest": None,
            "legs": None,
            "feet": None,
            "hands": None,
        }

    def display_info(self) -> None:
        print(f"Player: {self.name}\n\n=== Inventory ===\n")
        self.inventory.display_info()
        print("\n=== Stats ===\n")
        self.stats.display_info()

    def equip_weapon(self, weapon: Weapon) -> None:
        if self.equipped_weapon:
            self.inventory.add_item(self.equipped_weapon)
        self.equipped_weapon = weapon
        self.inventory.remove_item(weapon)
    
    def unequip_weapon(self) -> None:
        if self.equipped_weapon:
            self.inventory.add_item(self.equipped_weapon)
            self.equipped_weapon = None

    def equip_armor(self, armor: Armor) -> None:
        slot = armor.slot.value  # e.g., "chest"
        current = self.equipped_armor.get(slot)

        if current:
            self.inventory.add_item(current)

        self.equipped_armor[slot] = armor
        self.inventory.remove_item(armor)

    def unequip_armor(self, slot: str) -> None:
            current = self.equipped_armor.get(slot)
            if current:
                self.inventory.add_item(current)
                self.equipped_armor[slot] = None

    def get_total_defense(self) -> int:
        total = 0
        for piece in self.equipped_armor.values():
            if piece:
                total += piece.defense
        return total

    def __repr__(self) -> str:
        return f"Player(Lv.{self.stats.get_level()}, HP:{self.stats.get_hp()}/{self.stats.get_max_hp()})"