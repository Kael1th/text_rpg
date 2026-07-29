class Stats:
    def __init__(self) -> None:
        self.__level = 1
        self.__exp = 0
        self.__max_exp = 100
        self.__hp = 100
        self.__max_hp = 100
        self.__stat_points = 5
        self.__strength = 0
        self.__vitality = 0
        self.__agility = 0
        self.__intelligence = 0
    
    def display_info(self) -> None:
        print(f"Level: {self.get_level()}\n"
            f"Progression: {self.get_exp()}/{self.get_max_exp()} exp\n"
            f"Stat Points: {self.get_stat_points()}\n"
            f"Strength: {self.get_strength()}\n"
            f"Vitality: {self.get_vitality()}\n"
            f"Agility: {self.get_agility()}\n"
            f"Intelligence: {self.get_intelligence()}")

    def get_level(self) -> int:
        return (self.__level)

    def get_exp(self) -> int:
        return (self.__exp)

    def get_max_exp(self) -> int:
        return (self.__max_exp)

    def get_hp(self) -> int:
        return (self.__hp)

    def get_max_hp(self) -> int:
        return (self.__max_hp)

    def get_stat_points(self) -> int:
        return (self.__stat_points)

    def get_strength(self) -> int:
        return (self.__strength)

    def get_vitality(self) -> int:
        return (self.__vitality)

    def get_agility(self) -> int:
        return (self.__agility)

    def get_intelligence(self) -> int:
        return (self.__intelligence)

    def is_alive(self) -> bool:
            return self.get_hp() > 0
    
    def take_damage(self, amount: int) -> None:
        self.__hp = max(0, self.get_hp() - amount)

    def heal(self, amount: int) -> None:
        self.__hp = min(self.get_max_hp(), self.get_hp() + amount)

    def add_exp(self, amount: int) -> None:
        self.__exp = self.get_exp() + amount
        while self.get_exp() >= self.get_max_exp():
            self.__exp = self.get_exp() - self.get_max_exp()
            self.__level = self.get_level() + 1
            self.__stat_points = self.get_stat_points() + 5
            self.__max_exp = 100 * (self.get_level() ** 2)