# === Stage 18: Сборка занятия ===
# Project: YogaFlow
def build_session(poses, focus, duration, target=None):
    focus_poses = [p for p in poses if p.get("focus") == focus]
    if not focus_poses:
        return []
    if target:
        focus_poses = [p for p in focus_poses if p.get("target") == target]
        if not focus_poses:
            return []
    duration = max(duration, 0)
    session = []
    remaining = duration
    while remaining > 0 and len(session) < len(focus_poses):
        pose = focus_poses[len(session) % len(focus_poses)]
        hold = pose.get("duration", 10)
        if remaining < hold:
            hold = remaining
        session.append({
            "name": pose["name"],
            "hold": hold,
            "focus": focus,
        })
        remaining -= hold
    return session


def session_summary(session):
    total = sum(p["hold"] for p in session)
    return {
        "session": session,
        "focus": session[0]["focus"] if session else None,
        "duration": total,
        "count": len(session),
    }


if __name__ == "__main__":
    poses = [
        {"name": "Поза горы", "focus": "стабильность", "duration": 10},
        {"name": "Поза дерева", "focus": "баланс", "duration": 15},
        {"name": "Поза дерева", "focus": "баланс", "duration": 15},
        {"name": "Поза ребенка", "focus": "расслабление", "duration": 20},
        {"name": "Поза кошки", "focus": "спина", "duration": 10},
    ]
    print(session_summary(build_session(poses, "баланс", 30)))
    print(session_summary(build_session(poses, "спина", 25, target="облегчённый")))
