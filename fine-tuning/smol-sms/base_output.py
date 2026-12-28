import json
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


MODEL = "HuggingFaceTB/SmolLM2-135M-Instruct"
INSTRUCTION = (
    "Extract the fields as JSON with keys type, amount, balance, date. "
    "type is debit or credit. date is YYYY-MM-DD. "
    "Use null for balance if it is not in the SMS. "
    "Reply with JSON only"    
)

tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL)
model.eval()

rows = [json.loads(line) for line in open("sms_alerts.jsonl", encoding="utf-8")][:4]

for row in rows:
    messages = [{"role": "user", "content": f"{INSTRUCTION}\n\nSMS: {row['input']}"}]
    inputs = tokenizer.apply_chat_template(
        messages, tokenize=True, add_generation_prompt=True, return_tensors="pt"
    )

    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=80, do_sample=False)

    new_tokens = out[0][inputs["input_ids"].shape[1]:]
    reply = tokenizer.decode(new_tokens, skip_special_tokens=True)
    print("=" * 60)
    print("SMS:     ", row["input"])
    print("CORRECT: ", row["output"])
    print("MODEL:")
    print(reply.strip())
    

def exact_match(reply, target_string):
    try:
        parsed = json.loads(reply)
    except json.JSONDecodeError:
        return False

    return parsed == json.loads(target_string)

target = '{"type": "debit", "amount": 5, "balance": 1000, "date": "2024-03-01"}'

missing_date = '{"type": "debit", "amount": 5, "balance": 1000}'
chatty = 'Sure! {"type": "debit", "amount": 5, "balance": 1000, "date": "2024-03-01"}'

print(exact_match(missing_date, target))
print(exact_match(chatty, target))