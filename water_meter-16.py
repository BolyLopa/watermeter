# === Stage 16: Поиск дубликатов ===
# Project: WaterMeter
def normalize_field(value):
    if value is None:
        return ""
    text = str(value).strip().lower()
    return text


def normalize_name(name):
    text = normalize_field(name)
    words = text.split()
    cleaned = []
    for word in words:
        if word in ("у", "и", "на", "по", "в", "с", "о", "из", "к", "до"):
            continue
        cleaned.append(word)
    return " ".join(cleaned)


def normalize_place(place):
    text = normalize_field(place)
    text = text.replace("г.", "г").replace("город", "город")
    return text


def normalize_rate(rate):
    text = normalize_field(rate)
    try:
        return float(text)
    except (ValueError, TypeError):
        return ""


def normalize_date(date):
    if date is None:
        return ""
    if isinstance(date, str):
        parts = date.split(".")
        if len(parts) == 3:
            return f"{parts[2]}.{parts[1]}.{parts[0]}"
        return date
    return ""


def normalize_tuple(record):
    return (
        normalize_name(record.get("название")),
        normalize_place(record.get("место")),
        normalize_rate(record.get("тариф")),
        normalize_date(record.get("дата поверки")),
    )


def find_duplicate_counters(counters):
    normalized_map = {}
    duplicates = []
    for record in counters:
        key = normalize_tuple(record)
        if key in normalized_map:
            duplicates.append((normalized_map[key], record))
        else:
            normalized_map[key] = record
    return duplicates
