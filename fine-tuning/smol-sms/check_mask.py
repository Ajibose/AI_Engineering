from datasets import Dataset
from trl import SFTConfig, SFTTrainer
from split_sms import make_record, split

INSTRUCTION = (
    "Extract the field as JSON with keys type, amount, balance, date. "
    "type is debit or credit. date is YYYY-MM-DD. "
    "Use null for balance if it is not in the SMS. "
    "Reply with JSON only"
)

def to_row(r):
    return {
        "prompt": [{"role": "user", "content": f"{INSTRUCTION}\n\nSMS: {r['sms']}"}],
        "completion": [{"role": "assistant", "content": r["json"]}],
    }

records = [make_record(i) for i in range(30)]
train, val, test = split(records)
train_ds = Dataset.from_list([to_row(r) for r in train])

config = SFTConfig(
    output_dir="sms-json-out",
    completion_only_loss=True,
    per_device_train_batch_size=2,
    num_train_epochs=1,
    logging_steps=1,
    bf16=False,
)

trainer = SFTTrainer(
    model="HuggingFaceTB/SmolLM2-135M-Instruct",
    args=config,
    train_dataset=train_ds,
)

batch = next(iter(trainer.get_train_dataloader()))
print("row length:", batch["attention_mask"].sum(dim=1).tolist())
print("Scored:   ", (batch["labels"] != -100).sum(dim=1).tolist())