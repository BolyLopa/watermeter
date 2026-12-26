# === Stage 24: Аномальные значения ===
# Project: WaterMeter
from statistics import mean, pstdev


def detect_anomalies(values, threshold_multiplier=2.0):
    if len(values) < 2:
        return []

    values = list(values)
    avg = mean(values)
    std = pstdev(values)

    if std == 0:
        return []

    lower_bound = avg - threshold_multiplier * std
    upper_bound = avg + threshold_multiplier * std

    anomalies = []
    for index, value in enumerate(values):
        if value < lower_bound or value > upper_bound:
            anomalies.append((index, value))

    return anomalies


def find_outlier_index(values):
    anomalies = detect_anomalies(values)
    return anomalies[0][0] if anomalies else None


def z_scores(values):
    if len(values) < 2:
        return {}

    values = list(values)
    avg = mean(values)
    std = pstdev(values)

    if std == 0:
        return {}

    scores = {}
    for index, value in enumerate(values):
        scores[index] = abs(value - avg) / std

    return scores


def is_anomalous(value, avg, std, threshold_multiplier=2.0):
    if std == 0:
        return False

    return value < (avg - threshold_multiplier * std) or value > (avg + threshold_multiplier * std)
