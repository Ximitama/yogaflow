# === Stage 15: Массовое обновление ===
# Project: YogaFlow
data_layer.py

import copy

DEFAULT_SEQUENCE = {
    "name": "Вечерняя релаксация",
    "level": "beginner",
    "duration": 15,
    "focus": "расслабление",
}


def find_sequences(data, **criteria):
    return [seq for seq in data if all(seq.get(k) == v for k, v in criteria.items())]


def preview_changes(sequences, changes):
    result = []
    for seq in sequences:
        updated = copy.deepcopy(seq)
        for key, value in changes.items():
            updated[key] = value
        result.append({"name": seq["name"], "changes": updated})
    return result


def apply_changes(data, indices, changes):
    for index, seq in enumerate(data):
        if index in indices:
            seq.update(changes)
    return data


if __name__ == "__main__":
    data = [
        {"name": "Утреннее пробуждение", "level": "beginner", "duration": 20, "focus": "энергия"},
        {"name": "Силовая практика", "level": "intermediate", "duration": 40, "focus": "сила"},
        {"name": "Вечерняя релаксация", "level": "beginner", "duration": 15, "focus": "расслабление"},
    ]
    preview = preview_changes(find_sequences(data, level="beginner"), changes={"focus": "осознанность"})
    for item in preview:
        print(f"{item['name']}: {item['changes']}")
    apply_changes(data, [0, 2], {"focus": "осознанность"})
    print("Данные после обновления:", data)
