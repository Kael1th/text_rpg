from Data.Items.factory import (
    ItemBuildError,
    ItemDataError,  # Specific: bad JSON / file issues
    ItemFactory,
    ItemFactoryError,
    ItemNotFoundError,
)
from Data.player import Player
from loop import game_loop
from renderer import TextRenderer


def main():
    
    # === Load items ===

    try:
        ItemFactory.load_from_json()
    except ItemDataError as e:
        print(f"[FATAL] Could not load items: {e}")
        return

    # === Start game loop ===

    player1 = Player(input("Enter your name: "))

    try:
        player1.inventory.add_item(ItemFactory.create("excalibur"))
        player1.inventory.add_item(ItemFactory.create("diamond_chest"))
    except ItemNotFoundError as e:
        print(f"[ERROR] {e}")
    except ItemBuildError as e:
        print(f"[ERROR] Corrupt item data: {e}")
    except ItemFactoryError as e:
        print(f"[ERROR] Factory issue: {e}")

    loop = game_loop(player1)

    TextRenderer.run(loop)

    print(f"\nFinal status: {player1}")


if __name__ == "__main__":
    main()
