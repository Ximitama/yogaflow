# === Stage 24: Что требует внимания ===
# Project: YogaFlow
def summarize_attention(data):
    """
    Сводка «что требует внимания» для последовательностей йоги.

    data — список словарей, каждый из которых описывает последовательность:
        {
            "name": str,
            "level": str,
            "duration": int,
            "focus": str,
            "poses": [
                {"name": str, "duration": int, "completed": bool},
                ...
            ],
        }

    Функция возвращает словарь с тремя группами проблемных записей:
        - overdue:    последовательности, срок которых истёк
        - stuck:      последовательности, в которых есть недоведённые позы
        - incomplete: последовательности, длительность которых не совпадает
                      со суммой длительностей поз

    Вспомогательные константы и определения определены внутри модуля.
    """

    LATE_DAYS = 7
    INCOMPLETE_THRESHOLD = 0.01

    overdue = []
    stuck = []
    incomplete = []

    for sequence in data:
        name = sequence.get("name", "без названия")
        duration = sequence.get("duration", 0)
        poses = sequence.get("poses", [])

        deadline = sequence.get("deadline")
        if deadline is not None and deadline < _now_days():
            overdue.append({
                "name": name,
                "level": sequence.get("level"),
                "focus": sequence.get("focus"),
                "deadline": deadline,
            })

        pending = [pose for pose in poses if not pose.get("completed", False)]
        if pending:
            stuck.append({
                "name": name,
                "level": sequence.get("level"),
                "focus": sequence.get("focus"),
                "pending": [pose["name"] for pose in pending],
            })

        pose_total = sum(pose.get("duration", 0) for pose in poses)
        if abs(pose_total - duration) > INCOMPLETE_THRESHOLD:
            incomplete.append({
                "name": name,
                "level": sequence.get("level"),
                "focus": sequence.get("focus"),
                "declared": duration,
                "actual": pose_total,
            })

    return {
        "overdue": overdue,
        "stuck": stuck,
        "incomplete": incomplete,
    }


def _now_days():
    """Текущая дата в днях от эпохи для сравнения со сроками."""
    from datetime import date, timedelta

    return (date.today() - timedelta(days=1)).toordinal()
