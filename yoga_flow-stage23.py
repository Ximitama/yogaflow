# === Stage 23: Активность по дням недели ===
# Project: YogaFlow
from collections import defaultdict
from datetime import datetime


def _normalize_day_key(day: str) -> str:
    """Приводим строку дня недели к формату, понятному для сопоставления."""
    mapping = {
        "пн": "понедельник",
        "вт": "вторник",
        "ср": "среда",
        "чт": "четверг",
        "пт": "пятница",
        "сб": "суббота",
        "вс": "воскресенье",
    }
    normalized = day.strip().lower()
    return mapping.get(normalized, normalized)


def _format_day_label(day: str) -> str:
    """Формируем читаемый заголовок дня недели."""
    normalized = _normalize_day_key(day)
    if len(normalized) == 2:
        return normalized.upper()
    return normalized


def _parse_session_line(line: str) -> tuple[str, str]:
    """Разбираем строку занятия в кортеж (день, длительность)."""
    parts = line.split()
    day = parts[0]
    duration = 0
    for token in parts[1:]:
        if token.isdigit():
            duration = int(token)
            break
    return _normalize_day_key(day), duration


def build_week_activity_map(sessions: list[str]) -> dict[str, dict]:
    """Строит карту активности по дням недели из списка занятий.

    sessions: список строк вида 'понедельник 45' или 'пн 30'.
    Возвращает словарь, где ключ — день недели, а значение —
    словарь с количеством занятий и суммарной длительностью.
    """
    activity: dict[str, dict] = defaultdict(lambda: {"sessions": 0, "minutes": 0})
    for line in sessions:
        line = line.strip()
        if not line:
            continue
        day, duration = _parse_session_line(line)
        activity[day]["sessions"] += 1
        activity[day]["minutes"] += duration
    return dict(activity)


def format_activity_map(activity: dict[str, dict]) -> str:
    """Форматирует карту активности в читаемый текстовый отчёт."""
    if not activity:
        return "За эту неделю занятий не зафиксировано."

    lines: list[str] = ["Активность по дням недели:"]
    for day, data in activity.items():
        label = _format_day_label(day)
        sessions = data["sessions"]
        minutes = data["minutes"]
        if minutes:
            hours = minutes // 60
            remaining = minutes % 60
            duration = f"{hours} ч {remaining} мин" if remaining else f"{hours} ч"
        else:
            duration = "—"
        lines.append(f"  {label}: {sessions} занятий, {duration}")
    return "\n".join(lines)


def print_week_activity(sessions: list[str]) -> None:
    """Печатает отчёт об активности по дням недели."""
    activity = build_week_activity_map(sessions)
    print(format_activity_map(activity))


if __name__ == "__main__":
    sample_sessions = [
        "понедельник 45",
        "вторник 30",
        "среда 60",
        "пятница 45",
        "воскресенье 30",
    ]
    print_week_activity(sample_sessions)
