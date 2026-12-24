from __future__ import annotations

import json
from pathlib import Path


def load_jsonl(path):
    lines = [line.strip() for line in Path(path).read_text(encoding="utf-8").splitlines()]
    non_empty = [line for line in lines if line]
    if not non_empty:
        return []
    if non_empty[0].startswith("{"):
        return [json.loads(line) for line in non_empty]
    if len(non_empty) % 2:
        raise ValueError(f"Нечётное число строк в {path}: пары должны быть en / reglish")
    return [
        {"en": non_empty[i], "reglish": non_empty[i + 1]}
        for i in range(0, len(non_empty), 2)
    ]
