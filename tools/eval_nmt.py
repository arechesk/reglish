#!/usr/bin/env python3
"""Оценка NMT EN->Reglish: exact/teacher-match/chrF/BLEU."""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--data", required=True, help="JSONL или двухстрочный TXT с полями en, reglish")
    ap.add_argument("--report", default="reports/nmt_eval.json")
    ap.add_argument("--preds", default=None)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--device", default="auto")
    ap.add_argument("--max-length", type=int, default=128)
    args = ap.parse_args()

    try:
        import sacrebleu
    except ImportError as e:
        raise SystemExit('Нужен sacrebleu: pip install -e ".[nmt]"') from e
    import reglish

    common = _load_module("tools_nmt_common", Path(__file__).with_name("tools_nmt_common.py"))
    infer = _load_module("infer_nmt", Path(__file__).with_name("infer_nmt.py"))

    rows = common.load_jsonl(args.data)
    if args.limit > 0:
        rows = rows[:args.limit]
    src = [r["en"] for r in rows]
    ref = [r["reglish"] for r in rows]
    tok, model, device, torch = infer.load_model(args.model, args.device)
    pred = infer.translate_texts(src, tok, model, device, torch, max_length=args.max_length)

    exact = sum(1 for p, r in zip(pred, ref) if p.strip() == r.strip())
    teacher_exact = sum(1 for s, p in zip(src, pred) if reglish.translate(s).strip() == p.strip())
    report = {
        "count": len(rows),
        "exact_match": exact / len(rows) if rows else 0.0,
        "teacher_exact_match": teacher_exact / len(rows) if rows else 0.0,
        "chrf": sacrebleu.corpus_chrf(pred, [ref]).score,
        "bleu": sacrebleu.corpus_bleu(pred, [ref]).score,
        "model": args.model,
        "data": args.data,
    }
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    Path(args.report).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.preds:
        Path(args.preds).parent.mkdir(parents=True, exist_ok=True)
        with Path(args.preds).open("w", encoding="utf-8") as f:
            for s, p, r in zip(src, pred, ref):
                f.write(json.dumps({"en": s, "pred": p, "ref": r}, ensure_ascii=False) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
