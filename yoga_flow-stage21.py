# === Stage 21: Аномальные значения ===
# Project: YogaFlow
def detect_anomalies(name, values):
    if not values:
        return []
    n = len(values)
    mean = sum(values) / n
    variance = sum((v - mean) ** 2 for v in values) / n
    std = variance ** 0.5
    if std == 0:
        return []
    lower = mean - 3 * std
    upper = mean + 3 * std
    return [v for v in values if v < lower or v > upper]
