# === Stage 20: Общая сводка ===
# Project: WaterMeter
from collections import Counter

def summarize_meters(counters):
    if not counters:
        return {"total": 0, "by_place": {}, "latest": []}

    by_place = Counter()
    for counter in counters:
        by_place[counter["place"]] += 1

    latest = []
    for counter in counters:
        for reading in counter["readings"]:
            if not latest or reading["date"] > latest[0]["date"]:
                latest[0] = reading

    return {
        "total": len(counters),
        "by_place": dict(sorted(by_place.items())),
        "latest": latest,
    }


def summarize_readings(counters):
    readings = []
    for counter in counters:
        readings.extend(counter["readings"])

    if not readings:
        return []

    readings.sort(key=lambda r: r["date"], reverse=True)
    return readings[:5]


def report(counters):
    summary = summarize_meters(counters)
    print(f"Всего счётчиков: {summary['total']}")
    print("Распределение по месту:")
    for place, count in summary["by_place"].items():
        print(f"  {place}: {count}")

    latest = summary["latest"]
    print("Самые свежие записи:")
    for reading in latest:
        print(f"  {reading['date']} {reading['counter']} {reading['value']}")


if __name__ == "__main__":
    data = [
        {
            "name": "Коттедж",
            "place": "дача",
            "rate": 25.0,
            "calibration": "2023-01-15",
            "readings": [
                {"date": "2024-05-10", "value": 120.5},
                {"date": "2024-06-10", "value": 135.2},
            ],
        },
        {
            "name": "Частный дом",
            "place": "город",
            "rate": 20.0,
            "calibration": "2022-11-01",
            "readings": [
                {"date": "2024-06-05", "value": 90.0},
            ],
        },
    ]

    report(data)
