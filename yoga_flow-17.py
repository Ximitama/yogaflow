# === Stage 17: Смена статуса ===
# Project: YogaFlow
from enum import Enum


class SequenceStatus(Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class Sequence:
    def __init__(self, name, level, duration, focus):
        self.name = name
        self.level = level
        self.duration = duration
        self.focus = focus
        self.status = SequenceStatus.DRAFT
        self.reason = None

    def __repr__(self):
        return (
            f"Sequence(name={self.name!r}, "
            f"status={self.status.value!r}, "
            f"reason={self.reason!r})"
        )


_TRANSITIONS = {
    SequenceStatus.DRAFT: {
        SequenceStatus.SCHEDULED: "готово к расписанию",
        SequenceStatus.ARCHIVED: "архивируется без запуска",
    },
    SequenceStatus.SCHEDULED: {
        SequenceStatus.IN_PROGRESS: "начинается занятие",
        SequenceStatus.ARCHIVED: "отменяется из расписания",
    },
    SequenceStatus.IN_PROGRESS: {
        SequenceStatus.COMPLETED: "занятие завершено",
        SequenceStatus.SCHEDULED: "переносится на другой слот",
    },
    SequenceStatus.COMPLETED: {
        SequenceStatus.ARCHIVED: "переходит в архив",
    },
    SequenceStatus.ARCHIVED: set(),
}


def set_sequence_status(sequence, new_status, reason):
    if not isinstance(new_status, SequenceStatus):
        raise TypeError("статус должен быть объектом SequenceStatus")
    if new_status == sequence.status:
        raise ValueError("новый статус совпадает с текущим")
    allowed = _TRANSITIONS.get(sequence.status, set())
    if new_status not in allowed:
        raise ValueError(
            f"нельзя перейти из {sequence.status.value} в "
            f"{new_status.value}"
        )
    sequence.status = new_status
    sequence.reason = reason
    return sequence
