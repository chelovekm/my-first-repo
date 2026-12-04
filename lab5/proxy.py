from abc import ABC, abstractmethod

#Интерфейс
class Document(ABC):
    @abstractmethod
    def read(self):
        pass

#реальный субъект
class SecretDocument(Document):
    def __init__(self, content: str):
        self.content = content

    def read(self):
        print(f"Чтение секретного документа: '{self.content}'")

#прокси
class DocumentProxy(Document):
    def __init__(self, content: str, user_role: str):
        self._real_document = SecretDocument(content)
        self._user_role = user_role

    def read(self):
        # Дополнительная логика: проверка прав перед доступом к реальному объекту
        if self._user_role == "Admin":
            self._real_document.read()
        else:
            print(f"Доступ запрещен! Пользователь с ролью '{self._user_role}' не может читать этот документ.")

#пример использования
print("--- Паттерн: Прокси ---")
# Обычный пользователь пытается прочитать секретный файл
guest_doc = DocumentProxy("План захвата мира", "Guest")
guest_doc.read()  # Выведет отказ в доступе

#администратор читает файл
admin_doc = DocumentProxy("План захвата мира", "Admin")
admin_doc.read()  # Успешно выведет содержимое
