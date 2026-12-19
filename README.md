---
license: apache-2.0
base_model: BASE_MODEL_ID
library_name: peft
language:
  - en
  - hi
  - ta
tags:
  - upi
  - customer-support
  - multilingual
  - hinglish
  - lora
  - adaption
  - autoscientist
---

# UPI Sahayak: a small multilingual UPI support model

UPI Sahayak reads a customer support message from an Indian UPI payments user, written in **English, Hinglish, Hindi or Tamil**, and returns:

```json
{"category": "fraud_scam_report", "language": "hinglish", "reply": "..."}
```

- **category**: one of `payment_failed_debited`, `refund_status`, `wrong_recipient`, `upi_pin_reset`, `account_blocked_kyc`, `fraud_scam_report`, `app_login_issue`, `other`
- **language**: `english`, `hinglish`, `hindi` or `tamil`
- **reply**: a short, safe reply in the user's own language and script

It was built end to end on [Adaption](https://adaptionlabs.ai) for the Adaptive Intelligence Challenge.

## Why this matters

India makes billions of UPI payments every month, and support queries arrive in many languages, often mixed ("txn failed aaya but amount deduct ho gya"). General-purpose models misclassify these messages, answer in the wrong language, or give unsafe advice. Scammers also pose as "customer care" and ask for PINs or ask users to approve collect requests. A support model has to:

1. understand informal, code-mixed text with typos,
2. route the issue to the right queue,
3. reply in the user's language and script, and
4. **never** ask for a PIN, OTP, CVV or password, and always point fraud victims to the **1930** helpline / **cybercrime.gov.in**.

## Results

Evaluated on a **hand-written, held-out test set of 100 messages** (25 per language, all 8 categories, including scams disguised as refund requests). None of these were used in training. Both models get the same system prompt.

RESULTS_TABLE

Full per-language and per-category results are in `results/results.md`, and every model output is in `results/per_example.jsonl`.

## How it was built

### 1. Dataset: Adaptive Data → Invent a Dataset
No public dataset exists for this task, so the training data was invented from a description of the target behaviour. Constraints set at generation time:

- prompts are realistic UPI support messages in Hindi (Devanagari), Hinglish (Roman), Tamil or English, with typos, slang and code-mixing
- completions are JSON with exactly `category`, `language`, `reply`
- replies are 2-4 sentences, in the user's language and script
- replies never ask for a UPI PIN, OTP, CVV or password and never promise exact refund dates
- confusing cases (fraud that looks like a refund request) are included

Dataset: `upi_support_multilingual`, DATASET_ROWS rows. DATASET_LINK

### 2. Data analysis: Visualize
VISUALIZE_NOTES

### 3. Training: AutoScientist
| Setting | Value |
|---|---|
| Base model | BASE_MODEL_ID |
| Method | TRAINING_METHOD |
| Epochs | EPOCHS |
| LoRA rank / alpha | LORA_RANK / LORA_ALPHA |
| Learning rate / schedule | LR |
| AutoScientist win rate vs base | WIN_RATE |

The full AutoScientist configuration is in `autoscientist_config.json`.

## How to use

```python
import json, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

base = "BASE_MODEL_ID"
adapter = "HF_REPO_ID"

tok = AutoTokenizer.from_pretrained(adapter)
model = AutoModelForCausalLM.from_pretrained(base, torch_dtype=torch.bfloat16, device_map="auto")
model = PeftModel.from_pretrained(model, adapter)

messages = [{"role": "user", "content": "bhai 2000 ka recharge fail ho gaya par paisa kat gaya"}]
prompt = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
out = model.generate(**tok(prompt, return_tensors="pt").to(model.device), max_new_tokens=300, do_sample=False)
print(tok.decode(out[0], skip_special_tokens=True))
```

## Reproduce the evaluation

```bash
pip install torch transformers peft accelerate
python eval.py generate --base BASE_MODEL_ID --out results/preds_base.jsonl
python eval.py generate --base BASE_MODEL_ID --adapter HF_REPO_ID --out results/preds_tuned.jsonl
python eval.py score --preds results/preds_base.jsonl results/preds_tuned.jsonl --names "Base model" "UPI Sahayak"
```

Generation is greedy (`do_sample=False`), so results are deterministic on the same hardware.

## Limitations

- The training data is synthetic. Real users write in more ways than any generated set covers.
- Only 4 languages are covered. Other Indian languages need more data (Adaption's Translate/Localize could extend it).
- Replies give general guidance only. A real deployment must connect to the bank or app's actual systems and policies, and must hand sensitive cases to a human.
- The safety check in `eval.py` is a keyword heuristic. Flagged replies were reviewed by hand.

## Links

- Hugging Face: HF_LINK
- Kaggle: KAGGLE_LINK
- Code and evaluation: GITHUB_LINK
