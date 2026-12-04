#aдаптируемый класс
class FahrenheitSensor:
    def get_temperature_fahrenheit(self) -> float:
        # Пусть датчик возвращает 77 градусов Фаренгейта 25 °C
        return 77.0

#целевой интерфейc
class WeatherSystem(ABC):
    @abstractmethod
    def get_temperature(self) -> float:
        pass

#адаптер
class FahrenheitToCelsiusAdapter(WeatherSystem):
    def __init__(self, f_sensor: FahrenheitSensor):
        self._f_sensor = f_sensor

    def get_temperature(self) -> float:
        # Получаем данные в старом формате и конвертируем их в Цельсии
        f_temp = self._f_sensor.get_temperature_fahrenheit()
        c_temp = (f_temp - 32) * 5.0 / 9.0
        return round(c_temp, 1)

#пример использования
print("\n--- Паттерн: Адаптер ---")
old_sensor = FahrenheitSensor()
#без адаптера система не смогла бы работать с этим датчиком напрямую
adapter = FahrenheitToCelsiusAdapter(old_sensor)
print(f"Текущая температура: {adapter.get_temperature()} °C")
