# === Stage 23: Скользящее среднее ===
# Project: WaterMeter
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("Окно скользящего среднего должно быть положительным")
    if len(values) < window:
        raise ValueError("Недостаточно значений для расчёта скользящего среднего")

    window_values = deque(values[:window])
    averages = []
    for value in values[window - 1:]:
        window_values.append(value)
        averages.append(sum(window_values) / window)
    return averages


class WaterMeter:
    def __init__(self, name, location, tariff, calibration_date):
        self.name = name
        self.location = location
        self.tariff = tariff
        self.calibration_date = calibration_date
        self.readings = []

    def add_reading(self, value, date):
        self.readings.append((date, value))
        self.readings.sort(key=lambda item: item[0])

    def get_moving_average(self, window):
        values = [reading_value for _, reading_value in self.readings]
        return moving_average(values, window)


if __name__ == "__main__":
    meter = WaterMeter("Главный", "Центральный корпус", 25.5, "2024-01-15")
    meter.add_reading(100, "2024-01-01")
    meter.add_reading(120, "2024-02-01")
    meter.add_reading(110, "2024-03-01")
    meter.add_reading(130, "2024-04-01")
    meter.add_reading(140, "2024-05-01")
    print(meter.get_moving_average(3))
