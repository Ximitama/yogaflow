# === Stage 25: Экспорт в JSON ===
# Project: YogaFlow
def serialize_sequence_to_json(sequence, indent=2, sort_keys=True):
    """Конвертирует последовательность йоги в JSON-строку с отступами и сортировкой ключей."""
    import json

    data = {
        "name": sequence.name,
        "level": sequence.level,
        "duration": sequence.duration,
        "focus": sequence.focus,
        "poses": [
            {
                "name": pose.name,
                "duration": pose.duration,
                "level": pose.level,
            }
            for pose in sequence.poses
        ],
    }

    return json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


if __name__ == "__main__":
    class Pose:
        def __init__(self, name, duration, level):
            self.name = name
            self.duration = duration
            self.level = level

    class Sequence:
        def __init__(self, name, level, duration, focus, poses):
            self.name = name
            self.level = level
            self.duration = duration
            self.focus = focus
            self.poses = poses

    poses = [
        Pose("Поза горы", 5, "начальный"),
        Pose("Поза дерева", 30, "средний"),
        Pose("Поза warriors I", 45, "средний"),
    ]
    seq = Sequence("Утро сбалансированного дня", "начальный", 20, "расслабление", poses)
    print(serialize_sequence_to_json(seq))
