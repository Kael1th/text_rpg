from Data.Items.item import Item


class Inventory:
    def __init__(self) -> None:
        self.__items = []

    def display_info(self) -> None:
        for item in self.get_items():
            item.display_info()

    def get_items(self) -> list[Item]:
        return (self.__items.copy())

    def add_item(self, item: Item) -> None:
        self.__items.append(item)

    def remove_item(self, item) -> bool:
        if item in self.get_items():
            self.__items.remove(item)
            return True
        return False

    def __len__(self) -> int:
        return len(self.get_items())