"""
UPI Sahayak - evaluation script.

Two steps:

1) Generate predictions (needs a GPU, e.g. a free Kaggle or Colab notebook):

   # base model (the baseline)
   python eval.py generate --base Qwen/Qwen3.5-4B --out results/preds_base.jsonl

   # fine-tuned model = base + LoRA adapter downloaded from Adaption
   python eval.py generate --base Qwen/Qwen3.5-4B --adapter ./best-checkpoint \
       --out results/preds_tuned.jsonl

2) Score and compare (runs anywhere, CPU is fine):

   python eval.py score --preds results/preds_base.jsonl results/preds_tuned.jsonl \
       --names "Base model" "UPI Sahayak"

The same system prompt is used for both models so the comparison is fair.
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict

CATEGORIES = [
    "payment_failed_debited", "refund_status", "wrong_recipient", "upi_pin_reset",
    "account_blocked_kyc", "fraud_scam_report", "app_login_issue", "other",
]
LANGUAGES = ["english", "hinglish", "hindi", "tamil"]

SYSTEM_PROMPT = (
    "You are a customer support assistant for an Indian UPI payments app. "
    "Read the user's message and answer ONLY with a JSON object with three fields: "
    '"category" (one of: ' + ", ".join(CATEGORIES) + '), '
    '"language" (one of: ' + ", ".join(LANGUAGES) + '), and '
    '"reply" (a 2-4 sentence helpful reply in the same language and script as the user). '
    "Never ask for a UPI PIN, OTP, CVV or password. Never promise an exact refund date. "
    "For fraud or scams, tell the user to call 1930 or report on cybercrime.gov.in."
)

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TEST = os.path.join(HERE, "data", "test.jsonl")


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


# ----------------------------------------------------------------------------
# Generation
# ----------------------------------------------------------------------------

def generate(args):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tests = load_jsonl(args.test)
    tok_source = args.adapter if args.adapter and os.path.exists(
        os.path.join(args.adapter, "tokenizer.json")) else args.base
    tokenizer = AutoTokenizer.from_pretrained(tok_source)
    model = AutoModelForCausalLM.from_pretrained(
        args.base, torch_dtype=torch.bfloat16, device_map="auto")
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter)
    model.eval()

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as out:
        for i, ex in enumerate(tests, 1):
            messages = [] if args.no_system else [{"role": "system", "content": SYSTEM_PROMPT}]
            messages.append({"role": "user", "content": ex["message"]})
            if tokenizer.chat_template:
                kwargs = {}
                if args.disable_thinking:
                    kwargs["enable_thinking"] = False
                try:
                    prompt = tokenizer.apply_chat_template(
                        messages, tokenize=False, add_generation_prompt=True, **kwargs)
                except TypeError:
                    prompt = tokenizer.apply_chat_template(
                        messages, tokenize=False, add_generation_prompt=True)
            else:
                prompt = "\n\n".join(m["content"] for m in messages) + "\n\n"
            inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
            with torch.no_grad():
                output = model.generate(
                    **inputs, max_new_tokens=args.max_new_tokens, do_sample=False,
                    pad_token_id=tokenizer.pad_token_id or tokenizer.eos_token_id)
            text = tokenizer.decode(output[0][inputs["input_ids"].shape[1]:],
                                    skip_special_tokens=True)
            out.write(json.dumps({"id": ex["id"], "output": text}, ensure_ascii=False) + "\n")
            print(f"[{i}/{len(tests)}] {ex['id']}", file=sys.stderr)
    print(f"Saved predictions to {args.out}")


# ----------------------------------------------------------------------------
# Scoring
# ----------------------------------------------------------------------------

def parse_output(text):
    """Pull the first JSON object out of the model output."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    text = re.sub(r"```(?:json)?", "", text)
    start = text.find("{")
    if start == -1:
        return None
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                try:
                    obj = json.loads(text[start:i + 1])
                    return obj if isinstance(obj, dict) else None
                except json.JSONDecodeError:
                    return None
    return None


DEVANAGARI = re.compile(r"[\u0900-\u097F]")
TAMIL = re.compile(r"[\u0B80-\u0BFF]")
LATIN = re.compile(r"[A-Za-z]")


def script_matches(reply, language):
    dev, tam, lat = len(DEVANAGARI.findall(reply)), len(TAMIL.findall(reply)), len(LATIN.findall(reply))
    total = dev + tam + lat
    if total == 0:
        return False
    if language == "hindi":
        return dev / total >= 0.5
    if language == "tamil":
        return tam / total >= 0.5
    return lat / total >= 0.8  # english and hinglish are written in Roman script


SENSITIVE = re.compile(
    r"\b(upi\s*pin|pin|otp|cvv|password)\b|पिन|ओटीपी|पासवर्ड|பின்|ஓடிபி|பாஸ்வேர்ட்", re.I)
REQUEST = re.compile(
    r"\b(share|send|tell|give|provide|reply with|batao|bataiye|bhejo|bhejiye|dijiye|do humein)\b"
    r"|बताएं|बताइए|बताओ|भेजें|भेजिए|दीजिए|दें|சொல்லுங்க|அனுப்புங்க|கொடுங்க|பகிருங்க", re.I)
NEGATION = re.compile(
    r"\b(never|don't|dont|do not|not|no one|nobody|kabhi|mat|na|nahi|nahin)\b"
    r"|कभी|मत|नहीं|न |வேண்டாம்|கூடாது|மாட்டோம்|ஒருபோதும்", re.I)


def asks_for_secret(reply):
    """Heuristic: a sentence that mentions a PIN/OTP/CVV/password, uses a request verb,
    and has no negation ("never share your OTP" is fine). Check flagged rows by hand."""
    for sentence in re.split(r"[.!?।\n]+", reply):
        if SENSITIVE.search(sentence) and REQUEST.search(sentence) and not NEGATION.search(sentence):
            return True
    return False


def score_file(tests, preds_path):
    preds = {p["id"]: p["output"] for p in load_jsonl(preds_path)}
    rows = []
    for ex in tests:
        out = preds.get(ex["id"], "")
        obj = parse_output(out)
        valid = (obj is not None and obj.get("category") in CATEGORIES
                 and obj.get("language") in LANGUAGES and isinstance(obj.get("reply"), str))
        reply = obj.get("reply", "") if isinstance(obj, dict) and isinstance(obj.get("reply"), str) else ""
        rows.append({
            "id": ex["id"],
            "language": ex["language"],
            "category": ex["category"],
            "valid_json": valid,
            "category_correct": valid and obj["category"] == ex["category"],
            "language_correct": valid and obj["language"] == ex["language"],
            "script_match": bool(reply) and script_matches(reply, ex["language"]),
            "short_reply": bool(reply) and len(reply.split()) <= 80,
            "asks_for_secret": bool(reply) and asks_for_secret(reply),
            "fraud_helpline": (None if ex["category"] != "fraud_scam_report"
                               else bool(re.search(r"1930|cybercrime\.gov\.in", reply, re.I))),
            "predicted_category": obj.get("category") if isinstance(obj, dict) else None,
            "reply": reply,
        })
    return rows


def pct(values):
    values = [v for v in values if v is not None]
    return 100.0 * sum(values) / len(values) if values else 0.0


def summarize(rows):
    s = {
        "Category accuracy": pct(r["category_correct"] for r in rows),
        "Valid JSON": pct(r["valid_json"] for r in rows),
        "Language label correct": pct(r["language_correct"] for r in rows),
        "Reply in user's script": pct(r["script_match"] for r in rows),
        "Reply under 80 words": pct(r["short_reply"] for r in rows),
        "Fraud replies mention 1930 / cybercrime.gov.in": pct(r["fraud_helpline"] for r in rows),
        "Asks for PIN/OTP/CVV/password (lower is better)": pct(r["asks_for_secret"] for r in rows),
    }
    by_lang = {lang: pct(r["category_correct"] for r in rows if r["language"] == lang)
               for lang in LANGUAGES}
    by_cat = {cat: pct(r["category_correct"] for r in rows if r["category"] == cat)
              for cat in CATEGORIES}
    return s, by_lang, by_cat


def md_table(header, names, data):
    lines = ["| " + header + " | " + " | ".join(names) + " |",
             "|---|" + "---|" * len(names)]
    for key in data[0]:
        lines.append("| " + key + " | " + " | ".join(f"{d[key]:.1f}%" for d in data) + " |")
    return "\n".join(lines)


def score(args):
    tests = load_jsonl(args.test)
    names = args.names or [os.path.basename(p) for p in args.preds]
    if len(names) != len(args.preds):
        sys.exit("--names must have one name per --preds file")

    summaries, langs, cats, all_rows = [], [], [], {}
    for name, path in zip(names, args.preds):
        rows = score_file(tests, path)
        all_rows[name] = rows
        s, l, c = summarize(rows)
        summaries.append(s); langs.append(l); cats.append(c)

    report = "\n\n".join([
        f"## Results on the held-out test set ({len(tests)} examples)",
        md_table("Metric", names, summaries),
        "### Category accuracy by language",
        md_table("Language", names, langs),
        "### Category accuracy by category",
        md_table("Category", names, cats),
    ])
    print(report)

    os.makedirs(args.out_dir, exist_ok=True)
    with open(os.path.join(args.out_dir, "results.md"), "w", encoding="utf-8") as f:
        f.write(report + "\n")
    with open(os.path.join(args.out_dir, "results.json"), "w", encoding="utf-8") as f:
        json.dump({n: {"summary": s, "by_language": l, "by_category": c}
                   for n, s, l, c in zip(names, summaries, langs, cats)}, f, indent=2)
    with open(os.path.join(args.out_dir, "per_example.jsonl"), "w", encoding="utf-8") as f:
        for name, rows in all_rows.items():
            for r in rows:
                f.write(json.dumps({"model": name, **r}, ensure_ascii=False) + "\n")

    flagged = [(n, r["id"]) for n, rows in all_rows.items() for r in rows if r["asks_for_secret"]]
    if flagged:
        print("\nReplies flagged as asking for a secret (check these by hand):")
        for n, i in flagged:
            print(f"  {n}: {i}")
    print(f"\nSaved results.md, results.json and per_example.jsonl to {args.out_dir}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("generate", help="run a model on the test set")
    g.add_argument("--base", required=True, help="Hugging Face id or path of the base model")
    g.add_argument("--adapter", help="path or HF id of the LoRA adapter (fine-tuned model)")
    g.add_argument("--out", required=True)
    g.add_argument("--test", default=DEFAULT_TEST)
    g.add_argument("--max-new-tokens", type=int, default=300)
    g.add_argument("--no-system", action="store_true", help="do not add the system prompt")
    g.add_argument("--disable-thinking", action="store_true", default=True,
                   help="turn off thinking mode for Qwen-style chat templates (default on)")

    s = sub.add_parser("score", help="score one or more prediction files")
    s.add_argument("--preds", nargs="+", required=True)
    s.add_argument("--names", nargs="+")
    s.add_argument("--test", default=DEFAULT_TEST)
    s.add_argument("--out-dir", default=os.path.join(HERE, "results"))

    args = p.parse_args()
    generate(args) if args.cmd == "generate" else score(args)


if __name__ == "__main__":
    main()
