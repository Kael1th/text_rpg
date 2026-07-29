from __future__ import annotations

from collections.abc import Generator
from typing import Any

from Data.Items.armor import Armor
from Data.Items.weapon import Weapon
from Data.player import Player
from renderer import TextRenderer


def game_loop(
    player: Player
) -> Generator[dict[str, Any], str | None, None]:
    """
    Pure game logic. Yields state dicts, expects player choices via .send().
    """
    yield {"phase": "start"}

    while True:
        # ── Player Turn ─────────────────────────────────────────
        choice = yield {
            "phase": "menu_choice",
            "options": ["Explore", "Inventory", "Stats", "Quit"],
        }

        if choice == "1":  # Attack
            goblin = {"name": "Goblin", "hp": 30, "attack": 5, "reward": 25}
            combat = combat_loop(player, goblin)
        
            TextRenderer.run(combat)

        elif choice == "2":  # Inventory
            items = player.inventory.get_items()
            inv_choice = yield {
                "phase": "inventory",
                "items": [(i + 1, item.name) for i, item in enumerate(items)],
            }

            # Parse inventory choice
            if inv_choice and inv_choice != "0":
                try:
                    idx = int(inv_choice) - 1
                    if 0 <= idx < len(items):
                        item = items[idx]
                        choice = yield {
                            "phase": "inspect",
                            "text": f"{item.display_info()}\n",
                            "item": item,
                            "options": ["Equip", "Unequip", "Cancel"],
                        }
                        if choice == "1":

                            if isinstance(item, Weapon):
                                player.equip_weapon(item)
                                yield {"phase": "log", "text": f"Equipped {item.name}."}
                                
                            elif isinstance(item, Armor):
                                player.equip_armor(item)
                                yield {"phase": "log", "text": f"Equipped {item.name} ({item.armor_type.value})."}

                            else:
                                yield {"phase": "log", "text": "You can't equip that."}

                        elif choice == "2":

                            if isinstance(item, Weapon):
                                if player.equipped_weapon == item:
                                    player.unequip_weapon()
                                    yield {"phase": "log", "text": f"Unequipped {item.name}."}
                                else:
                                    yield {"phase": "log", "text": "That weapon isn't equipped."}
                                    
                            elif isinstance(item, Armor):
                                slot = item.slot.value
                                if player.equipped_armor.get(slot) == item:
                                    player.unequip_armor(slot)
                                    yield {"phase": "log", "text": f"Unequipped {item.name}."}
                                else:
                                    yield {"phase": "log", "text": "That armor isn't equipped."}

                            else:
                                yield {"phase": "log", "text": "Nothing to unequip."}

                        elif choice == "3":
                            pass
                        else:
                            yield {"phase": "log", "text": "Invalid selection."}
                    else:
                        yield {"phase": "log", "text": "Invalid selection."}
                except ValueError:
                    yield {"phase": "log", "text": "Not a number."}
            else:
                yield {"phase": "log", "text": "You closed your inventory."}

        elif choice == "3":  # Stats
            yield {
                "phase": "stats",
                "player": player,
            }

        elif choice == "4":  # Quit
            return

        else:
            yield {"phase": "log", "text": "Invalid command."}
            continue  # Skip enemy turn


def combat_loop(
    player: Player,
    enemy: dict[str, Any],
) -> Generator[dict[str, Any], str | None, None]:
    """
    Pure game logic. Yields state dicts, expects player choices via .send().
    """
    yield {"phase": "combat_start", "enemy_name": enemy["name"], "enemy_hp": enemy["hp"]}

    while enemy["hp"] > 0 and player.stats.is_alive():
        # ── Player Turn ─────────────────────────────────────────
        choice = yield {
            "phase": "player_turn",
            "player_hp": player.stats.get_hp(),
            "player_max_hp": player.stats.get_max_hp(),
            "enemy_name": enemy["name"],
            "enemy_hp": enemy["hp"],
            "options": ["Attack", "Inventory", "Stats", "Flee"],
        }

        if choice == "1":  # Attack
            weapon = player.equipped_weapon
            dmg = weapon.damage if weapon else 5
            enemy["hp"] -= dmg

            yield {
                "phase": "log",
                "text": f"You hit {enemy['name']} for {dmg} damage!",
            }

        elif choice == "2":  # Inventory
            items = player.inventory.get_items()
            inv_choice = yield {
                "phase": "inventory",
                "items": [(i + 1, item.name) for i, item in enumerate(items)],
            }

            # Parse inventory choice
            if inv_choice and inv_choice != "0":
                try:
                    idx = int(inv_choice) - 1
                    if 0 <= idx < len(items):
                        item = items[idx]
                        yield {"phase": "log", "text": f"You inspect {item.name}."}
                    else:
                        yield {"phase": "log", "text": "Invalid selection."}
                except ValueError:
                    yield {"phase": "log", "text": "Not a number."}
            else:
                yield {"phase": "log", "text": "You closed your inventory."}

        elif choice == "3":  # Stats
            player.stats.display_info()
            continue  # Skip enemy turn

        elif choice == "4":  # Flee
            yield {"phase": "combat_end", "result": "fled"}
            return

        else:
            yield {"phase": "log", "text": "Invalid command."}
            continue  # Skip enemy turn

        # ── Enemy Turn ──────────────────────────────────────────
        if enemy["hp"] > 0:
            dmg = enemy["attack"]
            player.stats.take_damage(dmg)
            yield {
                "phase": "log",
                "text": f"{enemy['name']} hits you for {dmg} damage!",
            }

    # ── Combat Over ───────────────────────────────────────────
    if not player.stats.is_alive():
        yield {"phase": "combat_end", "result": "defeat"}
    else:
        player.stats.add_exp(enemy["reward"])
        yield {"phase": "combat_end", "result": "victory"}