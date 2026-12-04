from abc import ABC, abstractmethod

#реализатор интерфейс
class Currency(ABC):
    @abstractmethod
    def get_symbol(self) -> str:
        pass

#конкретные реализаторы
class Ruble(Currency):
    def get_symbol(self) -> str:
        return "₽"

class Dollar(Currency):
    def get_symbol(self) -> str:
        return "$"

#абстракция, платеж
class Payment(ABC):
    def __init__(self, currency: Currency):
        self._currency = currency  # Тот самый "мост" к реализации

    @abstractmethod
    def make_payment(self, amount: float):
        pass

#расширенные абстракции (Способы оплаты)
class CardPayment(Payment):
    def make_payment(self, amount: float):
        symbol = self._currency.get_symbol()
        print(f"Оплата {amount} {symbol} произведена банковской картой.")

class CryptoPayment(Payment):
    def make_payment(self, amount: float):
        symbol = self._currency.get_symbol()
        print(f"Оплата {amount} {symbol} произведена криптовалютным переводом.")

#пример использования:
print("\n--- Паттерн: Мост ---")
# Создаем рублевую карту
ruble_card = CardPayment(Ruble())
ruble_card.make_payment(5000)

#долларовые крипто-платежи
dollar_crypto = CryptoPayment(Dollar())
dollar_crypto.make_payment(150)
