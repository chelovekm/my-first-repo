class GameConfig:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # Инициализируем настройки только при первом создании
            cls._instance.difficulty = "Normal"
            cls._instance.sound_volume = 80
        return cls._instance

    def show_settings(self):
        print(f"Настройки игры: Сложность = {self.difficulty}, Громкость = {self.sound_volume}")

# Пример использования:
config1 = GameConfig()
config1.difficulty = "Hard"

config2 = GameConfig()
# Выведет 'Hard', так как config1 и config2 — это один и тот же объект в памяти
config2.show_settings() 

print(f"Ссылки одинаковы? {config1 is config2}")  # да
