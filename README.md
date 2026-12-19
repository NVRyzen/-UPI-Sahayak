# 🇮🇳 UPI Sahayak

### Multilingual AI for Digital Payment Support and Fraud Awareness

![Python](https://img.shields.io/badge/Python-3.10+-3776AB)
![Model](https://img.shields.io/badge/Model-Qwen3.5--4B-purple)
![FineTuning](https://img.shields.io/badge/Fine--Tuning-LoRA-green)
![Training](https://img.shields.io/badge/Training-SFT-orange)
![Languages](https://img.shields.io/badge/Languages-4-blue)
![Platform](https://img.shields.io/badge/Platform-Adaption-black)

A domain-specific multilingual AI assistant designed to improve
customer support for India's Unified Payments Interface (UPI)
ecosystem through Large Language Model (LLM) fine-tuning,
synthetic data generation and parameter-efficient adaptation.

Developed for the **Adaptive Intelligence Challenge 2026**,
organized by Adaption and HackCulture.

---

## 🔗 Project Links

| Resource | Link |
|---|---|
| Hugging Face Model | [View Model](https://huggingface.co/NVRyzen10/adaption_upi_support_multilingual) |
| Kaggle Model | [View Model](https://www.kaggle.com/models/caprishabh10/upi-sahayak) |
| GitHub Repository | [Source Code](https://github.com/NVRyzen/-UPI-Sahayak) |
| Base Model | [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) |
| Training Platform | [Adaption](https://adaptionlabs.ai/) |

---

## 📖 Overview

UPI Sahayak explores how domain-specific language model
fine-tuning can make digital payment support more accessible
to users across India's diverse linguistic landscape.

The project focuses on understanding informal customer complaints,
regional language variations, code-mixed conversations and
potentially fraudulent payment scenarios.

The model is designed to:

- Understand multilingual customer complaints.
- Identify the language of incoming messages.
- Classify payment-related issues.
- Recognize potential fraud and scam indicators.
- Generate structured JSON responses.
- Provide concise, safety-conscious support guidance.
- Respond in the user's language and writing script.

---

## 🎯 Problem Statement

Digital payment users frequently encounter challenges involving:

- Failed transactions with account debits.
- Delayed refunds.
- Payments sent to incorrect recipients.
- UPI PIN recovery.
- Account restrictions and KYC verification.
- Financial fraud and impersonation scams.
- Application login issues.
- Language barriers in customer support.

Customers often communicate using informal expressions,
spelling mistakes, abbreviations and mixed languages.

UPI Sahayak investigates whether a specialized language model
can help automate initial complaint classification and
response generation while supporting multilingual accessibility.

---

## 💡 Proposed Solution

The project adapts Qwen3.5-4B using Supervised Fine-Tuning
(SFT) and Low-Rank Adaptation (LoRA).

The intended output contains three structured fields.

| Field | Purpose |
|---|---|
| category | Identifies the customer complaint |
| language | Detects the user's language |
| reply | Generates a contextual support response |

This structured format allows future integration with payment
applications, customer support systems, ticketing platforms
and conversational interfaces.

---

## 🌐 Supported Languages

| Language | Writing Script |
|---|---|
| English | Latin |
| Hindi | Devanagari |
| Hinglish | Romanized Hindi and English |
| Tamil | Tamil |

---

## 📂 Complaint Categories

| Category | Description |
|---|---|
| payment_failed_debited | Payment failed but money was deducted |
| refund_status | Refund tracking and delays |
| wrong_recipient | Payment sent to an incorrect recipient |
| upi_pin_reset | UPI PIN recovery and reset |
| account_blocked_kyc | Account restrictions and KYC issues |
| fraud_scam_report | Suspected fraud and financial scams |
| app_login_issue | Authentication and application access issues |
| other | Miscellaneous payment-related queries |

---

## 💬 Example Input and Expected Output

The following examples illustrate the intended model behaviour.
They are illustrative examples rather than measured inference results.

### Example 1 — Hinglish

**Input**

> Bhai mere account se 2000 kat gaye lekin payment failed dikha raha hai.

**Expected output**

```json
{
  "category": "payment_failed_debited",
  "language": "hinglish",
  "reply": "Apni UPI app mein transaction history check karein. Agar amount reverse nahi hua hai toh official support mein complaint raise karein."
}
```

### Example 2 — English

**Input**

> Someone pretending to be customer support is asking for my OTP to process a refund.

**Expected output**

```json
{
  "category": "fraud_scam_report",
  "language": "english",
  "reply": "Do not share your OTP or banking credentials. Contact your bank through its official support channel and report suspected fraud through 1930 or cybercrime.gov.in."
}
```

### Example 3 — Hindi

**Input**

> मैं अपना यूपीआई पिन भूल गया हूँ। इसे कैसे बदल सकता हूँ?

**Expected output**

```json
{
  "category": "upi_pin_reset",
  "language": "hindi",
  "reply": "अपनी यूपीआई ऐप में पिन रीसेट करने का विकल्प चुनें। केवल आधिकारिक ऐप के निर्देशों का पालन करें और अपना पिन किसी से साझा न करें।"
}
```

### Example 4 — Tamil

**Input**

> எனது பணம் திரும்ப வரவில்லை. என்ன செய்வது?

**Expected output**

```json
{
  "category": "refund_status",
  "language": "tamil",
  "reply": "உங்கள் பணப் பரிவர்த்தனை விவரங்களைச் சரிபார்க்கவும். பணம் திரும்ப வரவில்லை என்றால் அதிகாரப்பூர்வ வாடிக்கையாளர் சேவையைத் தொடர்பு கொள்ளவும்."
}
```

---

## 🏗️ Model Development Architecture

```mermaid
flowchart TD
    A[Problem Definition] --> B[Synthetic Data Generation]
    B --> C[Adaption Adaptive Data]

    C --> D[Original Dataset]
    C --> E[Augmented Dataset]

    D --> F[AutoScientist]
    E --> F

    G[Qwen3.5-4B Base Model] --> F

    F --> H[Supervised Fine-Tuning]
    H --> I[LoRA Adaptation]

    I --> J[Model V1]
    I --> K[Model V2]

    J --> L[AutoScientist Evaluation]
    K --> L

    L --> M[Adapter Release]

    M --> N[Hugging Face]
    M --> O[Kaggle]
```

---

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Programming and evaluation |
| Qwen3.5-4B | Pretrained foundation model |
| Adaption | AI model development platform |
| Invent a Dataset | Synthetic dataset generation |
| Adaptive Data | Dataset augmentation |
| AutoScientist | Automated fine-tuning and evaluation |
| LoRA | Parameter-efficient fine-tuning |
| SFT | Supervised fine-tuning |
| PyTorch | Deep learning and inference |
| Hugging Face Transformers | Model loading and inference |
| PEFT | LoRA adapter management |
| Safetensors | Model weight storage |
| JSON | Structured model responses |
| JSONL | Evaluation dataset storage |
| Git and GitHub | Version control and documentation |
| Kaggle | Model distribution |
| Hugging Face Hub | Model hosting |

---

## 📊 Dataset Development

### Synthetic Data Generation

The initial training dataset was generated using Adaption's
Invent a Dataset feature.

The generation process focused on creating realistic
customer support conversations involving:

- Informal customer complaints.
- Multilingual conversations.
- Code-mixed language.
- Typographical errors.
- Financial transaction disputes.
- Fraud-related scenarios.
- Structured JSON completions.
- Contextually appropriate support responses.

### Data Augmentation

Data augmentation was explored to increase training diversity
and investigate its effect on model performance.

| Dataset | Size |
|---|---:|
| Original synthetic dataset | 1,000 rows |
| Augmented dataset | 12,000 rows |
| Training rows reported by the published model card | 11,599 rows |
| Independent evaluation dataset prepared | 100 rows |

The augmented dataset size represents the dataset displayed
on the Adaption dashboard. The published model card reports
the number of adapted examples used for training.

### Dataset Domains

The published model card reports the following primary
training data domains.

| Domain | Distribution |
|---|---:|
| Personal Finance | 64% |
| Corporate and Business | 20% |
| Technology | 5% |
| Governance | 3% |
| Other domains | 8% |

---

## 🧠 Model Fine-Tuning

### Base Model

```text
Qwen/Qwen3.5-4B
```

The project uses transfer learning to adapt an existing
foundation model to the UPI customer support domain.

### Supervised Fine-Tuning

Supervised Fine-Tuning teaches the model to generate
desired outputs from labelled input-output examples.

The training objective encourages the model to learn:

- Complaint classification.
- Language identification.
- Structured response generation.
- Domain-specific vocabulary.
- Safety-conscious communication.

### Low-Rank Adaptation

LoRA enables efficient fine-tuning by introducing trainable
low-rank matrices while keeping the original pretrained
weights frozen.

The standard LoRA formulation is:

$$
W' = W + \frac{\alpha}{r}BA
$$

Where:

- W represents the original frozen weights.
- A and B represent trainable low-rank matrices.
- r represents the LoRA rank.
- Alpha controls the adapter scaling.

Benefits include:

- Reduced GPU memory requirements.
- Smaller downloadable model artifacts.
- Lower computational requirements.
- Efficient experimentation.
- Reusability of the original foundation model.

---

## ⚙️ Training Configuration

### Experiment V1 — Augmented Dataset

| Hyperparameter | Value |
|---|---|
| Base Model | Qwen/Qwen3.5-4B |
| Training Platform | Adaption AutoScientist |
| Training Method | SFT |
| Fine-Tuning Type | LoRA |
| Model Size | 4B |
| Dataset Size | 12,000 |
| Epochs | 4 |
| Learning Rate | 0.00001 |
| LoRA Rank | 32 |
| LoRA Alpha | 64 |
| LoRA Dropout | 0 |
| Batch Size | Automatic maximum |
| Learning Rate Scheduler | Cosine |
| Warmup Ratio | 0.06 |
| Weight Decay | 0.01 |
| Maximum Gradient Norm | 1 |
| Minimum Learning Rate Ratio | 0.1 |
| Evaluations | 5 |
| Train on Inputs | False |

### Target Modules

```text
q_proj
k_proj
v_proj
o_proj
gate_proj
up_proj
down_proj
```

The adapter targets both attention and feed-forward
projection layers.

---

## 🧪 Experimental Comparison

Two fine-tuning experiments were conducted to investigate
different dataset and training configurations.

| Configuration | Model V1 | Model V2 |
|---|---:|---:|
| Dataset | Augmented | Original |
| Dataset Size | 12,000 | 1,000 |
| Base Model | Qwen3.5-4B | Qwen3.5-4B |
| Training Method | LoRA SFT | LoRA SFT |
| Epochs | 4 | 4 |
| Learning Rate | 0.00001 | 0.00005 |
| LoRA Rank | 32 | 32 |
| LoRA Alpha | 64 | 64 |
| Training Status | Completed | Completed |
| Dashboard Score | 30.0% | 14.2% |

The V2 hyperparameters represent the configured starting
recipe. AutoScientist may adjust hyperparameters during
its optimization process.

### Experimental Observations

- Both training experiments completed successfully.
- The augmented experiment displayed a higher dashboard score.
- The V1 evaluation reported a 30% adapted-model win rate
  against a 70% base-model win rate.
- The published model card separately reports a 24% win rate
  for the personal-finance domain.
- Additional independent evaluation is required to establish
  task-specific classification accuracy and response quality.

The dashboard percentages should not be interpreted as
classification accuracy or percentage improvements.

Since dataset size and learning rate changed between
experiments, the results cannot independently establish
the effect of augmentation.

---

## 📈 Evaluation Methodology

A separate synthetic evaluation dataset containing 100
multilingual customer support examples has been prepared.

### Language Distribution

| Language | Test Examples |
|---|---:|
| English | 25 |
| Hindi | 25 |
| Hinglish | 25 |
| Tamil | 25 |
| Total | 100 |

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| Category Accuracy | Measures correct complaint classification |
| Language Accuracy | Measures correct language identification |
| JSON Validity | Checks for a parseable structured response |
| Script Matching | Checks language script consistency |
| Response Length | Checks response conciseness |
| Fraud Reporting Compliance | Checks for fraud reporting references |
| Sensitive Information Requests | Flags potentially unsafe responses |

### Evaluation Status

The evaluation script has been checked using mock predictions
to verify dataset compatibility and scoring functionality.

Independent inference-based evaluation of the base model
and both fine-tuned adapters remains pending.

Training-data overlap checks and manual review of evaluation
examples should be completed before reporting independent
benchmark results.

---

## 📦 Model Artifacts

The released model consists of LoRA adapter weights compatible
with Qwen3.5-4B.

| File | Purpose |
|---|---|
| adapter_model.safetensors | Trained adapter weights |
| adapter_config.json | LoRA configuration |
| tokenizer.json | Tokenization information |
| tokenizer_config.json | Tokenizer settings |
| chat_template.jinja | Conversation formatting |
| special_tokens_map.json | Special token definitions |

The extracted adapter weights are approximately 162 MB.

Inference requires loading the corresponding foundation
model alongside the adapter.

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/NVRyzen/-UPI-Sahayak.git UPI-Sahayak
cd UPI-Sahayak
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -U torch transformers accelerate peft safetensors
```

Use a Transformers version that supports Qwen3.5.

---

## 💻 Model Inference

The following example demonstrates the intended inference
workflow using Hugging Face Transformers and PEFT.

A compatible GPU with sufficient memory is recommended.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

BASE_MODEL = "Qwen/Qwen3.5-4B"

ADAPTER_MODEL = (
    "NVRyzen10/adaption_upi_support_multilingual"
)

tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)

if torch.cuda.is_available():
    dtype = (
        torch.bfloat16
        if torch.cuda.is_bf16_supported()
        else torch.float16
    )
else:
    dtype = torch.float32

base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    dtype=dtype,
    device_map="auto"
)

model = PeftModel.from_pretrained(
    base_model,
    ADAPTER_MODEL
)

model.eval()

messages = [
    {
        "role": "system",
        "content": (
            "You are a multilingual UPI customer support "
            "assistant. Return only a JSON object containing "
            "category, language and reply. Respond in the "
            "user's language. Never request sensitive "
            "banking credentials."
        )
    },
    {
        "role": "user",
        "content": (
            "Payment fail ho gaya lekin paise kat gaye."
        )
    }
]

prompt = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True,
    enable_thinking=False
)

inputs = tokenizer(
    prompt,
    return_tensors="pt"
).to(model.device)

with torch.inference_mode():
    outputs = model.generate(
        **inputs,
        max_new_tokens=300,
        do_sample=False
    )

response = tokenizer.decode(
    outputs[0][inputs["input_ids"].shape[1]:],
    skip_special_tokens=True
)

print(response)
```

This example is provided as a starting point for inference.
End-to-end compatibility with the published adapter has
not yet been independently verified.

---

## 🔍 Running the Evaluation

Place the evaluation dataset in:

```text
data/test.jsonl
```

Each line should follow this structure:

```json
{"id":"001","message":"My payment failed but money was deducted.","category":"payment_failed_debited","language":"english"}
```

### Evaluate the Base Model

```bash
mkdir -p results

python eval.py generate \
  --base Qwen/Qwen3.5-4B \
  --out results/preds_base.jsonl
```

### Evaluate the Published Adapter

```bash
python eval.py generate \
  --base Qwen/Qwen3.5-4B \
  --adapter NVRyzen10/adaption_upi_support_multilingual \
  --out results/preds_v1.jsonl
```

### Compare Predictions

```bash
python eval.py score \
  --preds results/preds_base.jsonl results/preds_v1.jsonl \
  --names "Base Model" "UPI Sahayak"
```

The current evaluation script uses BF16 precision.
A compatible GPU or an appropriate precision adjustment
is required.

### Generated Evaluation Artifacts

After successful evaluation, the script generates:

| File | Description |
|---|---|
| results/results.md | Human-readable evaluation report |
| results/results.json | Structured evaluation metrics |
| results/per_example.jsonl | Individual prediction assessments |

---

## 📁 Project Structure

```text
UPI-Sahayak/
├── data/
│   └── test.jsonl
├── results/
├── model_v1/
├── model_v2/
├── eval.py
├── requirements.txt
├── README.md
└── .gitignore
```

The model directories are maintained locally and excluded
from Git version control.

Model weights are distributed separately through
Hugging Face and Kaggle.

---

## 🛡️ Responsible AI and Financial Safety

Financial customer support requires careful handling of
sensitive user information.

The project incorporates the following behavioural objectives
into its training and evaluation design:

- Never request UPI PINs.
- Never request OTPs or CVVs.
- Never request passwords.
- Avoid guaranteeing exact refund dates.
- Avoid fabricating transaction statuses.
- Encourage official fraud reporting channels.
- Recommend appropriate escalation for sensitive cases.

These objectives require further validation before
production deployment.

The model cannot independently access bank accounts,
verify transactions, reverse payments or initiate refunds.

---

## ⚠️ Limitations

- Training data is synthetic and may not represent every
  real-world customer interaction.
- The current project focuses on four language categories.
- Independent model benchmarking remains incomplete.
- Automated safety checks rely partly on keyword heuristics.
- Script matching cannot fully distinguish English from Hinglish.
- Generated responses may contain inaccurate information.
- No live banking or payment infrastructure is connected.
- Human oversight is required for sensitive financial cases.

---

## 🔮 Future Improvements

- [ ] Complete independent multilingual benchmarking.
- [ ] Conduct systematic error analysis.
- [ ] Improve training dataset quality.
- [ ] Expand support to additional Indian languages.
- [ ] Implement Retrieval-Augmented Generation using verified documentation.
- [ ] Develop a FastAPI inference backend.
- [ ] Build an interactive Gradio demonstration.
- [ ] Integrate simulated transaction-status APIs.
- [ ] Implement human escalation workflows.
- [ ] Introduce continuous evaluation and model monitoring.
- [ ] Containerize the application using Docker.

---

## 🏆 Hackathon

| Detail | Information |
|---|---|
| Challenge | Adaptive Intelligence Challenge 2026 |
| Organizer | Adaption |
| Hackathon Partner | HackCulture |
| Theme | Build, Customize & Release Your Model |
| Submission Date | 19 December 2026 |
| Project | UPI Sahayak |

---

## 👨‍💻 Author

**Rishabh Maheshwari**

AI/ML and Generative AI Engineering Enthusiast

- [GitHub](https://github.com/NVRyzen)
- [LinkedIn](https://www.linkedin.com/in/rishabh-maheshwari-a29597215/)
- [Hugging Face](https://huggingface.co/NVRyzen10)
- [Kaggle](https://www.kaggle.com/caprishabh10)

---

## 🙏 Acknowledgements

- [Adaption](https://adaptionlabs.ai/) for dataset generation
  and automated model customization.
- [Qwen](https://huggingface.co/Qwen) for the foundation model.
- [Hugging Face](https://huggingface.co/) for model hosting
  and open-source machine learning tools.
- [Kaggle](https://www.kaggle.com/) for model distribution.
- [HackCulture](https://hackculture.io/) for organizing the
  hackathon experience.

---

## 📜 License

The underlying Qwen3.5-4B foundation model is released under
the Apache License 2.0.

Users should review the applicable model, adapter and repository
licenses before redistribution or deployment.

---

**Built with a focus on multilingual accessibility,
financial safety and practical AI engineering for India. 🇮🇳**
