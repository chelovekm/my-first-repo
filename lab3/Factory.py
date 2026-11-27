from abc import ABC, abstractmethod

#Интерфейс продукта
class Notification(ABC):
    @abstractmethod
    def send(self, message: str):
        pass

#Конкретные продукты
class EmailNotification(Notification):
    def send(self, message: str):
        print(f"Отправка Email с текстом: '{message}'")

class TelegramNotification(Notification):
    def send(self, message: str):
        print(f"Отправка Telegram-сообщения с текстом: '{message}'")

#Создатель (Фабрика)
class NotificationCreator(ABC):
    @abstractmethod
    def create_notification(self) -> Notification:
        pass

    def notify(self, message: str):
        # Бизнес-логика использует продукт, не заботясь о его конкретном типе
        notification = self.create_notification()
        notification.send(message)

Конкретные создатели
class EmailCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return EmailNotification()

class TelegramCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return TelegramNotification()

# Пример
def client_code(creator: NotificationCreator, message: str):
    creator.notify(message)

print("--- Фабричный метод ---")
client_code(EmailCreator(), "Ваш заказ принят!")
client_code(TelegramCreator(), "Ваш заказ отправлен курьеру!")
