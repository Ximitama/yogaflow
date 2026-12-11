# === Stage 19: Просмотр истории ===
# Project: YogaFlow
def format_sequence(seq):
    return (
        f"«{seq['name']}» — уровень {seq['level']}, "
        f"длительность {seq['duration']} мин, фокус: {seq['focus']}"
    )


def view_history(record):
    if record is None:
        print("Запись не найдена.")
        return
    print(f"ID: {record['id']}")
    print(format_sequence(record))
    print(f"Добавлено: {record['created_at']}")
    print("----")


if __name__ == "__main__":
    sample = {
        "id": 12,
        "name": "Утреннее пробуждение",
        "level": "Начальный",
        "duration": 20,
        "focus": "Гибкость и дыхание",
        "created_at": "2024-06-01 07:30",
    }
    view_history(sample)
    view_history(None)
