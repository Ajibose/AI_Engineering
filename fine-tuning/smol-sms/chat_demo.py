import json

from transformers import AutoTokenizer

from make_sms_data import build

SYSTEM = "Return the alert as JSON with type, amount, balance and date."
model_id = "HuggingFaceTB/SmolLM2-135M-Instruct"
tok = AutoTokenizer.from_pretrained(model_id)
row = build()[0]

messages = [
    {"role": "system", "content": SYSTEM},
    {"role": "user", "content": row["sms"]},
    {"role": "assistant", "content": json.dumps(row["output"])}
]

print(tok.apply_chat_template(messages, tokenize=False))