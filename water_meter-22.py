# === Stage 22: Месячный отчёт ===
# Project: WaterMeter
from datetime import datetime


def parse_date(value):
    if isinstance(value, datetime):
        return value
    return datetime.strptime(value, "%Y-%m-%d")


def month_key(date):
    return (date.year, date.month)


def group_by_month(records):
    grouped = {}
    for record in records:
        key = month_key(record["date"])
        grouped.setdefault(key, []).append(record)
    return grouped


def sum_values(records):
    total = 0
    for record in records:
        total += record["value"]
    return total


def average_value(records):
    if not records:
        return 0
    return sum_values(records) / len(records)


def compare_months(current_month, previous_month):
    current_total = sum_values(current_month)
    previous_total = sum_values(previous_month)
    difference = current_total - previous_total
    percent_change = (
        (difference / previous_total * 100) if previous_total else 0
    )
    return {
        "current_total": current_total,
        "previous_total": previous_total,
        "difference": difference,
        "percent_change": percent_change,
    }


def monthly_report(records):
    grouped = group_by_month(records)
    report = {}
    for month, month_records in sorted(grouped.items()):
        report[month] = {
            "count": len(month_records),
            "total": sum_values(month_records),
            "average": average_value(month_records),
        }
    return report


def build_monthly_report(records):
    report = monthly_report(records)
    months = sorted(report.keys())
    if len(months) < 2:
        return report
    current = report[months[-1]]
    previous = report[months[-2]]
    comparison = compare_months(
        current,
        previous,
    )
    comparison["current_count"] = current["count"]
    comparison["previous_count"] = previous["count"]
    comparison["current_average"] = current["average"]
    comparison["previous_average"] = previous["average"]
    return report, comparison


def print_monthly_report(report, comparison):
    print("Месячный отчёт")
    print("-" * 40)
    for month, data in report.items():
        print(
            f"{month}: "
            f"показаний={data['count']}, "
            f"сумма={data['total']}, "
            f"среднее={data['average']:.2f}"
        )
    if comparison:
        print("-" * 40)
        print("Сравнение с прошлым месяцем")
        print(
            f"Сумма: {comparison['current_total']} -> "
            f"{comparison['previous_total']}, "
            f"изменение: {comparison['difference']}, "
            f"процент: {comparison['percent_change']:.2f}%"
        )


if __name__ == "__main__":
    sample = [
        {"date": "2024-01-15", "value": 100},
        {"date": "2024-01-20", "value": 150},
        {"date": "2024-02-10", "value": 120},
        {"date": "2024-02-25", "value": 180},
        {"date": "2024-03-05", "value": 200},
    ]
    report, comparison = build_monthly_report(sample)
    print_monthly_report(report, comparison)
