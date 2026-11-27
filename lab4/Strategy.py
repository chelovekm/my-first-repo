from abc import ABC, abstractmethod

#Интерфейс стратегии
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float):
        pass

#Конкретные стратегии
class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number: str):
        self.card_number = card_number

    def pay(self, amount: float):
        print(f"Списание {amount} руб. с банковской карты (номер: {self.card_number}).")

class PayPalPayment(PaymentStrategy):
    def __init__(self, email: str):
        self.email = email

    def pay(self, amount: float):
        print(f"Списание {amount} руб. через электронный кошелек PayPal ({self.email}).")

#Контекст
class ShoppingCart:
    def __init__(self):
        self.amount = 0.0
        self._strategy: PaymentStrategy = None

    def set_payment_strategy(self, strategy: PaymentStrategy):
        self._strategy = strategy

    def checkout(self):
        if not self._strategy:
            raise ValueError("Способ оплаты не выбран!")
        self._strategy.pay(self.amount)

# Пример использования:
print("--- Паттерн: Стратегия ---")
cart = ShoppingCart()
cart.amount = 2499.50

# Оплачиваем картой
cart.set_payment_strategy(CreditCardPayment("4276-XXXX-XXXX-1122"))
cart.checkout()

# Меняем стратегию "на лету" и оплачиваем через PayPal
cart.set_payment_strategy(PayPalPayment("user@example.com"))
cart.checkout()
