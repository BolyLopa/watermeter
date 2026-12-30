# === Stage 26: Расход за период ===
# Project: WaterMeter
def read_date(text):
    parts = text.split()
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    return date(year, month, day)


def consumption_between(prev, cur, prev_after, cur_after):
    if prev_after == cur_after:
        return cur - prev
    return cur - prev + (prev_after - cur_after)


def monthly_consumption(meter, readings):
    dates = [reading["date"] for reading in readings]
    prev_date = min(dates)
    cur_date = max(dates)
    prev_reading = next(r for r in readings if r["date"] == prev_date)
    cur_reading = next(r for r in readings if r["date"] == cur_date)
    return consumption_between(
        prev_reading["value"],
        cur_reading["value"],
        prev_reading["prev_after"],
        cur_reading["cur_after"],
    )
