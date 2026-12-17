# === Stage 21: Недельный отчёт ===
# Project: WaterMeter
from datetime import datetime


def parse_date(text):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def format_table(headers, rows):
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))

    def fmt_row(cells):
        return " | ".join(str(c).ljust(widths[i]) for i, c in enumerate(cells))

    separator = "-+-".join("-" * w for w in widths)
    lines = [fmt_row(headers), separator]
    lines.extend(fmt_row(row) for row in rows)
    return "\n".join(lines)


def weekly_report(counters, readings, week_start):
    week_start = parse_date(week_start) or datetime.today().date()
    week_end = week_start + __import__("datetime").timedelta(days=6)
    today = datetime.today().date()

    rows = []
    for counter in counters:
        last_before = None
        for reading in sorted(readings, key=lambda r: r["date"] or today):
            r_date = parse_date(reading["date"]) or today
            if r_date > week_end:
                break
            if r_date >= week_start and last_before is not None:
                diff = reading["value"] - last_before["value"]
                tariff = (
                    counter["tariff"]
                    if isinstance(counter["tariff"], (int, float))
                    else (counter.get("tariff", {}).get("value", 0) if isinstance(counter["tariff"], dict) else 0)
                )
                cost = diff * tariff
                rows.append([
                    counter["name"],
                    counter["place"],
                    round(diff, 2),
                    round(cost, 2),
                ])
            last_before = reading

    headers = ["Счётчик", "Место", "Расход (м³)", "Стоимость"]
    return format_table(headers, rows)


if __name__ == "__main__":
    counters = [
        {"name": "Кухня", "place": "Квартира", "tariff": 25.0, "calibration": "2023-05-01"},
        {"name": "Сад", "place": "Участок", "tariff": {"value": 15.0}, "calibration": "2022-11-15"},
    ]
    readings = [
        {"counter": "Кухня", "value": 120.5, "date": "2024-01-02"},
        {"counter": "Кухня", "value": 150.2, "date": "2024-01-09"},
        {"counter": "Сад", "value": 300.0, "date": "2024-01-05"},
        {"counter": "Сад", "value": 345.7, "date": "2024-01-12"},
    ]
    week_start = "2024-01-01"
    print(weekly_report(counters, readings, week_start))
