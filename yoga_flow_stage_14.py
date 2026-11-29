# === Stage 14: Поиск дубликатов ===
# Project: YogaFlow
from typing import List


def normalize_focus(focus: str) -> str:
    """Нормализует строку фокуса: приводим к нижнему регистру,
    убираем лишние пробелы и упрощаем пунктуацию для сравнения."""
    if focus is None:
        return ""
    return " ".join(
        word.strip().lower()
        for word in str(focus).replace("-", " ").replace(",", " ").split()
    )


def normalize_level(level: str) -> str:
    """Нормализует уровень сложности, приводя к единому виду."""
    if level is None:
        return ""
    text = str(level).strip().lower()
    aliases = {
        "начинающий": "beginner",
        "новичок": "beginner",
        "продвинутый": "advanced",
        "опытный": "advanced",
        "эксперт": "expert",
        "мастер": "expert",
    }
    return aliases.get(text, text)


def normalize_duration(duration: float) -> float:
    """Приводит длительность к минутам с точностью до десятичных."""
    if duration is None:
        return 0.0
    return round(float(duration), 2)

# === Stage 14: Поиск дубликатов ===
# Project: YogaFlow
def normalize_sequence(seq: dict) -> tuple:
    """Нормализует поля последовательности для сравнения."""
    name = seq.get("название", "").strip().lower()
    level = str(seq.get("уровень", "")).strip().lower()
    duration = str(seq.get("длительность", "")).strip().lower()
    focus = (seq.get("фокус") or "").strip().lower()
    return (name, level, duration, focus)


def find_duplicate_sequences(sequences: list) -> list:
    """Находит дубликаты среди последовательностей по нормализованным полям."""
    seen = {}
    duplicates = []
    for seq in sequences:
        key = normalize_sequence(seq)
        if key in seen:
            duplicates.append(seq)
        else:
            seen[key] = seq
    return duplicates



def normalize_name(name: str) -> str:
    """Убирает лишние пробелы и приводит к нижнему регистру."""
    if name is None:
        return ""
    return " ".join(str(name).split()).lower()


def sequence_key(
    name: str,
    level: str,
    duration: float,
    focus: str,
) -> tuple:
    """Формирует нормализованную ключевую сигнатуру последовательности."""
    return (
        normalize_name(name),
        normalize_level(level),
        normalize_duration(duration),
        normalize_focus(focus),
    )


def find_duplicate_sequences(sequences: List[dict]) -> List[dict]:
    """Находит дубликаты среди последовательностей по нормализованным
    значениям полей: название, уровень, длительность и фокус.

    Возвращает список дублирующих записей (все копии, включая первую
    найденную)."""
    seen: dict = {}
    duplicates: List[dict] = []

    for sequence in sequences:
        key = sequence_key(
            sequence.get("name", ""),
            sequence.get("level", ""),
            sequence.get("duration", 0.0),
            sequence.get("focus", ""),
        )
        if key in seen:
            duplicates.append(sequence)
        else:
            seen[key] = sequence

    return duplicates
