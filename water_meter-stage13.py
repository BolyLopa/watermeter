# === Stage 13: Группировка ===
# Project: WaterMeter
from collections import Counter


def group_meters_by_place(meters):
    groups = {}
    for meter in meters:
        place = meter.get("место")
        if place not in groups:
            groups[place] = []
        groups[place].append(meter)
    return groups


def count_meters_by_place(meters):
    counts = Counter(meter.get("место") for meter in meters)
    return dict(counts)


if __name__ == "__main__":
    sample = [
        {"название": "Кухня", "место": "Квартира", "тариф": 20.0, "дата_поверки": "2024-01-15"},
        {"название": "Ванная", "место": "Квартира", "тариф": 20.0, "дата_поверки": "2024-02-10"},
        {"название": "Подвал", "место": "Частный дом", "тариф": 30.0, "дата_поверки": "2024-01-20"},
        {"название": "Уборка", "место": "Частный дом", "тариф": 30.0, "дата_поверки": "2024-03-05"},
    ]

    grouped = group_meters_by_place(sample)
    for place, meters in grouped.items():
        print(f"Место: {place}, счётчиков: {len(meters)}")
        for meter in meters:
            print(f"  - {meter['название']}")

    counts = count_meters_by_place(sample)
    print("Количество по местам:", counts)
