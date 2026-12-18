# === Stage 22: Топ записей ===
# Project: YogaFlow
from statistics import mean


def top_n_sequences(sequences, key, n):
    """Вернуть список из n «последовательность» с наибольшим значением key.

    key — callable, принимающий запись «последовательность» и возвращающий
    число. Если несколько записей имеют одинаковый ключ, порядок сохраняется
    как в исходном списке (стабильная сортировка).
    """
    if n < 0:
        raise ValueError("n должен быть неотрицательным")
    if n == 0:
        return []
    return sorted(sequences, key=key, reverse=True)[:n]


def average_duration(sequences):
    """Средняя длительность записей «последовательность» в минутах."""
    if not sequences:
        return 0.0
    return mean(seq.duration_minutes for seq in sequences)


def sequences_by_level(sequences, level):
    """Все «последовательность» заданного уровня, сохранённые в исходном порядке."""
    return [seq for seq in sequences if seq.level == level]


def most_focused(sequences, focus, n=5):
    """Топ-N «последовательность», фокусирующихся на заданном аспекте (focus)."""
    return top_n_sequences(
        sequences,
        key=lambda seq: (1 if seq.focus == focus else 0, seq.duration_minutes),
        n=n,
    )


def top_by_duration(sequences, n=5):
    """Топ-N «последовательность» по длительности в минутах."""
    return top_n_sequences(sequences, key=lambda seq: seq.duration_minutes, n=n)


if __name__ == "__main__":
    class Sequence:
        def __init__(self, name, level, duration_minutes, focus):
            self.name = name
            self.level = level
            self.duration_minutes = duration_minutes
            self.focus = focus

    demo = [
        Sequence("Солнечное приветствие", "beginner", 20, "дыхание"),
        Sequence("Сила", "intermediate", 45, "сила"),
        Sequence("Растяжка", "beginner", 30, "гибкость"),
        Sequence("Медитация", "advanced", 60, "осознанность"),
        Sequence("Баланс", "intermediate", 35, "баланс"),
    ]

    print("Топ-3 по длительности:", [s.name for s in top_by_duration(demo, 3)])
    print("Средняя длительность:", round(average_duration(demo), 2))
    print("Уровень beginner:", [s.name for s in sequences_by_level(demo, "beginner")])
    print("Топ-2 по focus=сила:", [s.name for s in most_focused(demo, "сила", 2)])
