#!/usr/bin/env python3
"""Дообучение seq2seq (MarianMT) на корпусе EN->Reglish."""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="Helsinki-NLP/opus-mt-en-fr")
    ap.add_argument("--data", default="data/nmt", help="директория с train/val/test в .jsonl или .txt (EN-строка, Reglish-строка)")
    ap.add_argument("--output", default="models/reglish-en-marian")
    ap.add_argument("--epochs", type=float, default=3)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--lr", type=float, default=3e-5)
    ap.add_argument("--max-length", type=int, default=128)
    ap.add_argument("--fp16", action="store_true")
    ap.add_argument("--grad-accum", type=int, default=1)
    ap.add_argument("--eval-steps", type=int, default=500)
    ap.add_argument("--save-steps", type=int, default=500)
    ap.add_argument("--logging-steps", type=int, default=50)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--resume-from", default=None, help="путь к чекпоинту для продолжения обучения (или True для последнего в --output)")
    args = ap.parse_args()

    try:
        from datasets import Dataset, DatasetDict
        from transformers import (
            AutoModelForSeq2SeqLM,
            AutoTokenizer,
            DataCollatorForSeq2Seq,
            Seq2SeqTrainer,
            Seq2SeqTrainingArguments,
        )
    except ImportError as e:
        raise SystemExit('NMT-зависимости не установлены. Установите: pip install -e ".[nmt]"') from e

    spec = importlib.util.spec_from_file_location("tools_nmt_common", str(Path(__file__).with_name("tools_nmt_common.py")))
    common = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = common
    spec.loader.exec_module(common)

    data_dir = Path(args.data)

    def read_split(name):
        for suffix in ("jsonl", "txt"):
            path = data_dir / f"{name}.{suffix}"
            if path.exists():
                return common.load_jsonl(path)
        return None

    splits = {}
    for key, name in (("train", "train"), ("validation", "val"), ("test", "test")):
        rows = read_split(name)
        if rows is not None:
            splits[key] = Dataset.from_list([{"en": r["en"], "reglish": r["reglish"]} for r in rows])
    if "train" not in splits:
        raise SystemExit(f"В {data_dir} не найден train.jsonl или train.txt")
    ds = DatasetDict(splits)

    tok = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForSeq2SeqLM.from_pretrained(args.model)

    def preprocess(batch):
        inp = tok(batch["en"], truncation=True, max_length=args.max_length)
        labels = tok(text_target=batch["reglish"], truncation=True, max_length=args.max_length)
        inp["labels"] = labels["input_ids"]
        return inp

    cols = ds["train"].column_names
    ds_tok = ds.map(preprocess, batched=True, remove_columns=cols)

    training_args = Seq2SeqTrainingArguments(
        output_dir=args.output,
        eval_strategy="steps",
        save_strategy="steps",
        learning_rate=args.lr,
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=args.batch_size,
        gradient_accumulation_steps=args.grad_accum,
        num_train_epochs=args.epochs,
        weight_decay=0.01,
        predict_with_generate=True,
        fp16=args.fp16,
        eval_steps=args.eval_steps,
        save_steps=args.save_steps,
        logging_steps=args.logging_steps,
        save_total_limit=2,
        seed=args.seed,
        report_to=[],
    )
    collator = DataCollatorForSeq2Seq(tok, model=model)
    trainer = Seq2SeqTrainer(
        model=model,
        args=training_args,
        train_dataset=ds_tok["train"],
        eval_dataset=ds_tok.get("validation"),
        processing_class=tok,
        data_collator=collator,
    )
    resume = args.resume_from
    if isinstance(resume, str) and resume.lower() == "true":
        resume = True
    trainer.train(resume_from_checkpoint=resume)
    trainer.save_model(args.output)
    tok.save_pretrained(args.output)
    metrics = trainer.evaluate()
    Path(args.output).mkdir(parents=True, exist_ok=True)
    (Path(args.output) / "eval_metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(metrics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
