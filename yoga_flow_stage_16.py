# === Stage 16: Избранное ===
# Project: YogaFlow
from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class YogaSequence:
    name: str
    level: int
    duration: int
    focus: str
    is_favourite: bool = False
    favourites: List[str] = field(default_factory=list)
