from Data.Items.enums import DamageType, WeaponType
from Data.Items.item import Item


class Weapon(Item):
    def __init__(self, name: str, weapon_type: WeaponType,
                damage: int, damage_type: DamageType,
                attack_speed: float) -> None:
        super().__init__(name)
        self.weapon_type = weapon_type
        self.damage = damage
        self.damage_type = damage_type
        self.attack_speed = attack_speed

    def display_info(self) -> None:
        print(f"\nItem: {self.name}\n"
            "Item Type: Weapon\n"
            f"Weapon Type: {self.weapon_type.value}\n"
            f"Damage: {self.damage} ({self.damage_type.value})\n"
            f"Attack Speed: {self.attack_speed}\n"
            f"Dps: {self.calculate_dps()}\n")

    def calculate_dps(self) -> float:
            return self.damage * self.attack_speed