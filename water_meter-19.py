# === Stage 19: Просмотр истории ===
# Project: WaterMeter
from datetime import date

READING_HISTORY_WIDTH = 80
READING_HISTORY_MAX_READINGS = 15


def _format_reading_date(reading_date):
    if reading_date is None:
        return "-"
    return reading_date.strftime("%Y-%m-%d")


def format_reading_history(counter, readings):
    """Выводит компактную историю показаний счётчика.

    counter - объект с полями name, place, rate, calibration_date,
    readings - список объектов с полями date и value.
    """
    header = (
        f"Счётчик [{counter.name}] "
        f"({counter.place}) "
        f"тариф {counter.rate} руб/м3"
    )
    print(header)
    if counter.calibration_date is not None:
        print(f"Поверка: {_format_reading_date(counter.calibration_date)}")
    print("-" * min(READING_HISTORY_WIDTH, len(header) + 12))

    if not readings:
        print("  История показаний пуста")
        return

    readings_sorted = sorted(readings, key=lambda r: r.date or date.min)
    print(f"  Показаний: {len(readings_sorted)}")
    print("-" * min(READING_HISTORY_WIDTH, len(header) + 12))

    for idx, reading in enumerate(readings_sorted, start=1):
        if idx > READING_HISTORY_MAX_READINGS:
            print(f"  ... и ещё {len(readings_sorted) - READING_HISTORY_MAX_READINGS} показаний")
            break
        line = (
            f"  {idx:>2}. {_format_reading_date(reading.date)}: "
            f"{reading.value:g} м3"
        )
        print(line.ljust(READING_HISTORY_WIDTH))


def preview_reading(counter, reading):
    """Выводит компактную строку-отчёт о единственной записи счётчика."""
    if reading is None:
        print("  Запись не найдена")
        return
    line = (
        f"[{counter.name}] {counter.place} "
        f"показание {reading.value:g} м3 "
        f"на {_format_reading_date(reading.date)}"
    )
    print(line.ljust(READING_HISTORY_WIDTH))
