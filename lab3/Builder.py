from abc import ABC, abstractmethod

# Продукт
class Character:
    def __init__(self):
        self.name = ""
        self.char_class = ""
        self.weapon = ""
        self.armor = ""

    def __str__(self):
        return f"Персонаж: {self.name} | Класс: {self.char_class} | Оружие: {self.weapon} | Броня: {self.armor}"

# Интерфейс строителя
class CharacterBuilder(ABC):
    @abstractmethod
    def reset(self):
        pass
    @abstractmethod
    def set_name(self, name: str):
        pass
    @abstractmethod
    def set_class(self, char_class: str):
        pass
    @abstractmethod
    def set_weapon(self, weapon: str):
        pass
    @abstractmethod
    def set_armor(self, armor: str):
        pass
    @abstractmethod
    def get_result(self) -> Character:
        pass

# Конкретный строитель
class HeroBuilder(CharacterBuilder):
    def __init__(self):
        self.reset()

    def reset(self):
        self._character = Character()

    def set_name(self, name: str):
        self._character.name = name
        return self  # Возвращаем self для поддержки цепочки вызовов (Fluent Interface)

    def set_class(self, char_class: str):
        self._character.char_class = char_class
        return self

    def set_weapon(self, weapon: str):
        self._character.weapon = weapon
        return self

    def set_armor(self, armor: str):
        self._character.armor = armor
        return self

    def get_result(self) -> Character:
        result = self._character
        self.reset()
        return result

# Директор (опционально, управляет порядком сборки)
class CharacterDirector:
    @staticmethod
    def build_mage(builder: CharacterBuilder, name: str) -> Character:
        return (builder.set_name(name)
                       .set_class("Маг")
                       .set_weapon("Посох")
                       .set_armor("Мантия")
                       .get_result())

# Пример использования:
print("\n--- Строитель ---")
builder = HeroBuilder()

# Создание через директора
mage = CharacterDirector.build_mage(builder, "Гэндальф")
print(mage)

# Создание вручную (произвольный порядок)
warrior = (builder.set_name("Артур")
                  .set_class("Воин")
                  .set_armor("Латы")
                  .set_weapon("Меч")
                  .get_result())
print(warrior)
