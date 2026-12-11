# === Stage 18: История изменений ===
# Project: WaterMeter
from datetime import date


class Counter:
    def __init__(self, name, place, rate, calibration_date):
        self.name = name
        self.place = place
        self.rate = rate
        self.calibration_date = calibration_date
        self.readings = []
        self.changes = []

    def add_reading(self, value, meter_date):
        self.readings.append(Reading(value, meter_date))

    def change_name(self, new_name):
        self.changes.append(Change("name", new_name, date.today()))

    def change_place(self, new_place):
        self.changes.append(Change("place", new_place, date.today()))

    def change_rate(self, new_rate):
        self.changes.append(Change("rate", new_rate, date.today()))

    def change_calibration_date(self, new_date):
        self.changes.append(Change("calibration_date", new_date, date.today()))

    def latest_change(self):
        if not self.changes:
            return None
        return self.changes[-1]

    def __repr__(self):
        return f"Counter(name={self.name!r}, place={self.place!r}, rate={self.rate!r})"


class Reading:
    def __init__(self, value, meter_date):
        self.value = value
        self.meter_date = meter_date

    def __repr__(self):
        return f"Reading(value={self.value!r}, meter_date={self.meter_date!r})"


class Change:
    def __init__(self, field, new_value, change_date):
        self.field = field
        self.new_value = new_value
        self.change_date = change_date

    def __repr__(self):
        return (
            f"Change(field={self.field!r}, new_value={self.new_value!r}, "
            f"change_date={self.change_date!r})"
        )


if __name__ == "__main__":
    meter = Counter("Kitchen", "Home", 15.5, date(2024, 1, 1))
    meter.add_reading(100, date(2024, 1, 5))
    meter.add_reading(150, date(2024, 2, 5))
    meter.change_name("Kitchen-2")
    print(meter)
    print(meter.latest_change())
    print(meter.changes)
