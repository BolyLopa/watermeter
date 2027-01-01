# === Stage 27: Топ записей ===
# Project: WaterMeter
from collections import Counter


class WaterMeter:
    def __init__(self, name, place, tariff, calibration_date):
        self.name = name
        self.place = place
        self.tariff = tariff
        self.calibration_date = calibration_date


def top_by_field(records, field, n):
    values = [getattr(record, field) for record in records]
    counter = Counter(values)
    return [value for value, _ in counter.most_common(n)]


def top_by_count(records, field, n):
    values = [getattr(record, field) for record in records]
    counter = Counter(values)
    return [value for value, _ in counter.most_common(n) if counter[value] > n]


def top_by_tariff(records, n):
    grouped = Counter(getattr(record, "tariff") for record in records)
    return [tariff for tariff, _ in grouped.most_common(n)]


def top_by_place(records, n):
    grouped = Counter(getattr(record, "place") for record in records)
    return [place for place, _ in grouped.most_common(n)]


def top_by_name(records, n):
    grouped = Counter(getattr(record, "name") for record in records)
    return [name for name, _ in grouped.most_common(n)]


def top_by_calibration_date(records, n):
    grouped = Counter(getattr(record, "calibration_date") for record in records)
    return [date for date, _ in grouped.most_common(n)]


if __name__ == "__main__":
    meters = [
        WaterMeter("Kitchen", "Apartment 5", 25.0, "2024-01-15"),
        WaterMeter("Bathroom", "Apartment 5", 30.0, "2024-02-15"),
        WaterMeter("Garden", "House 12", 15.0, "2024-01-15"),
        WaterMeter("Basement", "House 12", 20.0, "2024-03-15"),
        WaterMeter("Kitchen", "Apartment 3", 25.0, "2024-01-15"),
        WaterMeter("Bathroom", "Apartment 3", 30.0, "2024-02-15"),
    ]

    print("Top 3 by place:")
    for place in top_by_place(meters, 3):
        print(f"  {place}")

    print("Top 3 by tariff:")
    for tariff in top_by_tariff(meters, 3):
        print(f"  {tariff}")

    print("Top 3 by name:")
    for name in top_by_name(meters, 3):
        print(f"  {name}")

    print("Top 3 by calibration date:")
    for date in top_by_calibration_date(meters, 3):
        print(f"  {date}")

    print("Top 2 unique places:")
    for place in top_by_field(meters, "place", 2):
        print(f"  {place}")
