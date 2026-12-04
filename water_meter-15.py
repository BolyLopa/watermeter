# === Stage 15: Быстрые фильтры ===
# Project: WaterMeter
from datetime import datetime

def get_today_records(counters):
    today = datetime.now()
    result = []
    for counter in counters:
        if counter.get("дата_поверки") and datetime.fromisoformat(counter["дата_поверки"]).date() == today.date():
            result.append(counter)
    return result

def get_week_records(counters):
    today = datetime.now()
    start_of_week = today - timedelta(days=today.weekday())
    result = []
    for counter in counters:
        if counter.get("дата_поверки") and start_of_week <= datetime.fromisoformat(counter["дата_поверки"]).date() <= today.date():
            result.append(counter)
    return result

def get_overdue_records(counters, current_date):
    result = []
    for counter in counters:
        if counter.get("дата_поверки") and datetime.fromisoformat(counter["дата_поверки"]).date() < current_date.date():
            result.append(counter)
    return result

def filter_counters(counters, filter_type):
    if filter_type == "сегодня":
        return get_today_records(counters)
    elif filter_type == "на_этой_неделе":
        return get_week_records(counters)
    elif filter_type == "просроченные":
        return get_overdue_records(counters, datetime.now())
    return []
