from abc import ABC, abstractmethod

# Абстрактные продукты
class Sofa(ABC):
    @abstractmethod
    def lie_on(self):
        pass

class CoffeeTable(ABC):
    @abstractmethod
    def put_cup(self):
        pass

# Современные продукты
class ModernSofa(Sofa):
    def lie_on(self):
        print("Вы легли на удобный современный диван минималистичного дизайна.")

class ModernCoffeeTable(CoffeeTable):
    def put_cup(self):
        print("Чашка кофе поставлена на стеклянный журнальный столик.")

# Викторианские продукты
class VictorianSofa(Sofa):
    def lie_on(self):
        print("Вы сели на роскошный викторианский диван с резной обивкой.")

class VictorianCoffeeTable(CoffeeTable):
    def put_cup(self):
        print("Чашка чая поставлена на массивный деревянный столик.")

# Абстрактная фабрика
class FurnitureFactory(ABC):
    @abstractmethod
    def create_sofa(self) -> Sofa:
        pass
    
    @abstractmethod
    def create_coffee_table(self) -> CoffeeTable:
        pass

# Конкретная фабрика 1: Современная мебель
class ModernFurnitureFactory(FurnitureFactory):
    def create_sofa(self) -> Sofa:
        return ModernSofa()
    def create_coffee_table(self) -> CoffeeTable:
        return ModernCoffeeTable()

# Конкретная фабрика 2: Викторианская мебель
class VictorianFurnitureFactory(FurnitureFactory):
    def create_sofa(self) -> Sofa:
        return VictorianSofa()
    def create_coffee_table(self) -> CoffeeTable:
        return VictorianCoffeeTable()

# Пример использования:
def furnish_room(factory: FurnitureFactory):
    sofa = factory.create_sofa()
    table = factory.create_coffee_table()
    sofa.lie_on()
    table.put_cup()

print("\n--- Абстрактная фабрика ---")
print("Заказ современного комплекта:")
furnish_room(ModernFurnitureFactory())

print("\nЗаказ викторианского комплекта:")
furnish_room(VictorianFurnitureFactory())
