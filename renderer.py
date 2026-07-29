from collections.abc import Generator


class TextRenderer:
    """Handles all printing and input collection. Pure presentation layer."""

    @staticmethod
    def clear() -> None:
        """Clear the terminal screen cross-platform."""
        # ANSI escape code: clear screen + move cursor to top-left
        print("\033[2J\033[H", end="")

    @staticmethod
    def render(state: dict) -> str | None:
        """
        Render a single game state. Returns the player's input choice,
        or None for auto-advance states.
        """
        phase = state.get("phase")

        TextRenderer.clear()

        match phase:

            case "start":
                print(f"\n{'='*40}")
                print("  Welcome to the game!")
                print(f"{'='*40}")
                input("\nPress any key to start...")
                return None  # Auto-advance

            case "menu_choice":
                print("\n-- Menu --")
                for i, opt in enumerate(state["options"], 1):
                    print(f"  [{i}] {opt}")
                return input("> ").strip()
            
            case "combat_start":
                print(f"\n{'='*40}")
                print(f"  A {state['enemy_name']} approaches!")
                print(f"  Enemy HP: {state['enemy_hp']}")
                print(f"{'='*40}")
                input("\nPress any key to continue...")
                return None  # Auto-advance

            case "player_turn":
                print("\n-- Your Turn --")
                print(f"HP: {state['player_hp']}/{state['player_max_hp']}")
                print(f"Enemy: {state['enemy_name']} ({state['enemy_hp']} HP)")
                print("-" * 20)
                for i, opt in enumerate(state["options"], 1):
                    print(f"  [{i}] {opt}")
                return input("> ").strip()

            case "inventory":
                print("\n-- Inventory --")
                if state["items"]:
                    for num, name in state["items"]:
                        print(f"  [{num}] {name}")
                else:
                    print("  (empty)")
                print("  [0] Back")
                return input("> ").strip()

            case "inspect":
                for i, opt in enumerate(state["options"], 1):
                    print(f"  [{i}] {opt}")
                return input("> ").strip()

            case "stats":
                print("\n-- Stats --")
                if state["player"]:
                    state["player"].stats.display_info()
                else:
                    print("  (empty)")
                print("\n  [0] Back")
                return input("> ").strip()

            case "log":
                print(f"  >> {state['text']}")
                input("\nPress any key to continue...")
                return None  # Auto-advance

            case "combat_end":
                result = state["result"].upper()
                print(f"\n{'='*40}")
                print(f"  COMBAT ENDED: {result}")
                print(f"{'='*40}")
                input("\nPress any key to continue...")
                return None

            case _:
                print(f"\n[UNKNOWN PHASE: {phase}]")
                return None

    @classmethod
    def run(cls, loop: Generator[dict, str | None, None]) -> None:
        """
        Drive a game loop generator until it completes.
        """
        try:
            state = next(loop)  # Prime the generator
        except StopIteration:
            return

        while True:
            choice = cls.render(state)

            try:
                state = loop.send(choice)
            except StopIteration:
                break