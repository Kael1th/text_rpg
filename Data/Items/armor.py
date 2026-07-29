from Data.Items.enums import ArmorType, EquipmentSlot
from Data.Items.item import Item


class Armor(Item):
    def __init__(self, name: str, armor_type: ArmorType,
                slot: EquipmentSlot, defense: int,
                weight: float) -> None:
        super().__init__(name)
        self.armor_type = armor_type
        self.slot = slot
        self.defense = defense
        self.weight = weight

    def display_info(self) -> None:
        print(f"\nItem: {self.name}\n"
            "Item Type: Armor\n"
            f"Armor Type: {self.armor_type.value}\n"
            f"Equipment Slot: {self.slot.value}\n"
            f"Defense: {self.defense}\n"
            f"Weight: {self.weight}\n")