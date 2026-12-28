from transformers import AutoTokenizer
from rows import to_row
from split_sms import make_record

model_id = "HuggingFaceTB/SmolLM2-135M-Instruct"
tok = AutoTokenizer.from_pretrained(model_id)
row = to_row(make_record(1))

prompt_text = tok.apply_chat_template(row["prompt"], tokenize=False, add_generation_prompt=True)
full_text = tok.apply_chat_template(row["prompt"] + row["completion"], tokenize=False)


prompt_ids = tok(prompt_text, add_special_tokens=False)["input_ids"]
full_ids = tok(full_text, add_special_tokens=False)["input_ids"]

n = len(prompt_ids)
assert full_ids[:n] == prompt_ids, "prompt is not a prefix of the full chat"

labels = [-100] * n + full_ids[n:]

print(full_text)
print("total:", len(full_ids), "masked:", n, "scored:", len(full_ids) - n)
print("trained text:", repr(tok.decode(full_ids[n:])))