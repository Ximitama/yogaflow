# === Stage 20: Месячный отчёт ===
# Project: YogaFlow
from datetime import datetime


def parse_date(text):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Некорректная дата: {text!r}")


def current_month():
    return datetime.now().strftime("%Y-%m")


def month_key(date):
    return date.strftime("%Y-%m")


def summarize_by_focus(sequences):
    totals = {}
    for seq in sequences:
        focus = seq.get("focus", "общее")
        totals[focus] = totals.get(focus, 0) + 1
    return totals


def summarize_by_level(sequences):
    totals = {}
    for seq in sequences:
        level = seq.get("level", "любительский")
        totals[level] = totals.get(level, 0) + 1
    return totals


def summarize_by_duration(sequences):
    totals = {}
    for seq in sequences:
        minutes = int(seq.get("duration_minutes", 0))
        key = f"{minutes} мин"
        totals[key] = totals.get(key, 0) + 1
    return totals


def build_month_report(practice_records, month=None):
    if month is None:
        month = current_month()
    month = month_key(parse_date(month))
    records = [r for r in practice_records if month_key(parse_date(r["date"])) == month]
    return {
        "month": month,
        "sessions": len(records),
        "total_minutes": sum(int(r.get("duration_minutes", 0)) for r in records),
        "by_focus": summarize_by_focus(records),
        "by_level": summarize_by_level(records),
        "by_duration": summarize_by_duration(records),
    }


def build_previous_report(practice_records, month=None):
    if month is None:
        month = current_month()
    year, m = month.split("-")
    prev_m = str(int(m) - 1)
    if prev_m == "00":
        prev_m = "12"
        year = str(int(year) - 1)
    prev_month = f"{year}-{prev_m}"
    return build_month_report(practice_records, prev_month)


def compare_reports(current, previous):
    result = {}
    for label in ("sessions", "total_minutes"):
        current_val = current.get(label, 0)
        previous_val = previous.get(label, 0)
        delta = current_val - previous_val
        pct = (delta / previous_val * 100) if previous_val else 0
        result[label] = {
            "current": current_val,
            "previous": previous_val,
            "delta": delta,
            "pct": round(pct, 1),
        }
    return result
