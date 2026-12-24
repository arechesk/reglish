#!/usr/bin/env python3
"""Сбор teacher-корпуса EN->Reglish: английский источник + rule-based переводчик."""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

SENT_RE = re.compile(r"(?<=[.!?])\s+|\n+")
WORD_RE = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)?")
STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "is", "are",
    "was", "were", "that", "this", "it", "for", "with", "on", "at",
    "by", "from", "as", "be", "not", "you", "your", "we", "they",
}
TEXT_SUFFIXES = {".md", ".txt", ".rst"}
HF_ROWS_URL = "https://datasets-server.huggingface.co/rows"


def _worker_init():
    import reglish

    globals()["_translate"] = reglish.translate


def _worker_translate(sentence: str):
    return sentence, _translate(sentence)


def split_sentences(text: str) -> list[str]:
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"!?\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"(?m)^\s*[-*+]\s+", "", text)
    text = re.sub(r"(?m)^\s*\d+[.)]\s+", "", text)
    text = text.replace("**", "").replace("__", "")
    return [" ".join(part.strip().split()) for part in SENT_RE.split(text) if part.strip()]


def normalize_text(s: str) -> str:
    return " ".join(s.strip().split())


def good_sentence(s: str, min_chars: int, max_chars: int, min_words: int) -> bool:
    if len(s) < min_chars or len(s) > max_chars:
        return False
    if any(ch in s for ch in ("|", "#", "<", ">", "{", "}", "_", "*", "`", "[", "]", "\\", "\t", "@")):
        return False
    if "http" in s.lower() or "www." in s.lower():
        return False
    words = WORD_RE.findall(s)
    if len(words) < min_words:
        return False
    letters = sum(ch.isalpha() for ch in s)
    if letters < max(10, int(len(s) * 0.55)):
        return False
    if not ({w.lower() for w in words} & STOPWORDS):
        return False
    return True


def read_local_texts(paths: list[Path]) -> list[tuple[str, str]]:
    candidates = []
    for root in paths:
        files = [root] if root.is_file() else sorted(root.rglob("*"))
        for p in files:
            if not p.is_file() or p.suffix.lower() not in TEXT_SUFFIXES:
                continue
            if any(part in (".git", "node_modules", ".venv", ".venv-nmt", "__pycache__") for part in p.parts):
                continue
            if p.stat().st_size > 2_000_000:
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for s in split_sentences(text):
                candidates.append((normalize_text(s), p.name))
    return candidates


def fetch_hf_english(dataset: str, config: str, split: str, limit: int) -> list[tuple[str, str]]:
    candidates = []
    for offset in range(0, limit, 100):
        params = urllib.parse.urlencode(
            {"dataset": dataset, "config": config, "split": split, "offset": offset, "length": 100}
        )
        url = f"{HF_ROWS_URL}?{params}"
        with urllib.request.urlopen(url, timeout=60) as response:
            payload = json.load(response)
        rows = payload.get("rows", [])
        if not rows:
            break
        for row in rows:
            translation = row["row"].get("translation", {})
            en = translation.get("en") if isinstance(translation, dict) else row["row"].get("en")
            if en:
                candidates.append((normalize_text(en), f"hf:{dataset}/{config}/{split}"))
    return candidates


def split_pairs(pairs, val_ratio: float, test_ratio: float):
    n = len(pairs)
    n_test = max(1, int(n * test_ratio)) if n > 10 else 0
    n_val = max(1, int(n * val_ratio)) if n > 20 else 0
    test = pairs[:n_test]
    val = pairs[n_test:n_test + n_val]
    train = pairs[n_test + n_val:]
    return {"train": train, "val": val, "test": test}


def dump_jsonl(path: Path, rows) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return str(path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--texts", nargs="*", default=[], help="локальные файлы/директории с английским текстом")
    ap.add_argument("--hf-en-fr", action="store_true", help="взять английскую часть Helsinki-NLP/opus-100 (en-fr)")
    ap.add_argument("--hf-limit", type=int, default=25000)
    ap.add_argument("--out", default="data/nmt")
    ap.add_argument("--dummy-out", default="data/nmt_dummy")
    ap.add_argument("--max-sentences", type=int, default=15000)
    ap.add_argument("--min-chars", type=int, default=15)
    ap.add_argument("--max-chars", type=int, default=220)
    ap.add_argument("--min-words", type=int, default=4)
    ap.add_argument("--val-ratio", type=float, default=0.10)
    ap.add_argument("--test-ratio", type=float, default=0.10)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    if not args.texts and not args.hf_en_fr:
        ap.error("нужен --texts и/или --hf-en-fr")

    rnd = random.Random(args.seed)
    candidates = read_local_texts([Path(p) for p in args.texts])
    if args.hf_en_fr:
        candidates += fetch_hf_english("Helsinki-NLP/opus-100", "en-fr", "train", args.hf_limit)

    seen = set()
    uniq = []
    for en, source in candidates:
        en = normalize_text(en)
        key = en.lower()
        if key in seen or not good_sentence(en, args.min_chars, args.max_chars, args.min_words):
            continue
        seen.add(key)
        uniq.append((en, source))
    rnd.shuffle(uniq)
    needed = args.max_sentences if args.max_sentences > 0 else len(uniq)
    uniq = uniq[: max(needed * 2, needed)]

    workers = max(1, args.workers)
    pairs = []
    unchanged = 0
    with ProcessPoolExecutor(max_workers=workers, initializer=_worker_init) as pool:
        for (en, source), (_, reglish_text) in zip(uniq, pool.map(_worker_translate, [u[0] for u in uniq], chunksize=32)):
            reglish_text = normalize_text(reglish_text)
            if not reglish_text or reglish_text.lower() == en.lower():
                unchanged += 1
                continue
            pairs.append({"en": en, "reglish": reglish_text, "source": source, "teacher": "rule-based-v1.2"})
            if args.max_sentences > 0 and len(pairs) >= args.max_sentences:
                break
    pool.shutdown(wait=True)

    rnd.shuffle(pairs)
    splits = split_pairs(pairs, args.val_ratio, args.test_ratio)
    out = Path(args.out)
    files = {name: dump_jsonl(out / f"{name}.jsonl", rows) for name, rows in splits.items()}

    dummy_dir = Path(args.dummy_out)
    dummy = {
        "train": splits["train"][:800],
        "val": splits["val"][:100],
        "test": splits["test"][:100],
    }
    dummy_files = {name: dump_jsonl(dummy_dir / f"{name}.jsonl", rows) for name, rows in dummy.items()}

    stats = {
        "source_texts": list(args.texts),
        "hf_en_fr": args.hf_en_fr,
        "candidates": len(uniq),
        "unchanged": unchanged,
        "total": len(pairs),
        "train": len(splits["train"]),
        "val": len(splits["val"]),
        "test": len(splits["test"]),
        "dummy": {k: len(v) for k, v in dummy.items()},
        "seed": args.seed,
        "workers": workers,
        "teacher": "rule-based-v1.2",
        "files": files,
        "dummy_files": dummy_files,
    }
    (out / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    (dummy_dir / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
