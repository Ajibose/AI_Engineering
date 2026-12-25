import json
from pathlib import Path

OUT = Path("sms_alerts.jsonl")
N = 200 # number og rows to write

KINDS = ["debit", "credit", "card_payment"]

def make_row(i):
    kind = KINDS[i % 3]
    amount = 5 + (i * 37) % 495
    balance = 1000 + (i * 113) % 4000
    date = f"2024-03-{1 + i % 28:02d}"

    if kind == "debit":
         sms = f"Debit: USD {amount:.2f} on {date}. Balance USD {balance:.2f}."
    elif kind == "credit":
        sms = f"Credit: USD {amount:.2f} received {date}. Balance USD {balance:.2f}."
    else:
        sms = f"Card payment USD {amount:.2f} at SHOP on {date}. Avail bal USD {balance:.2f}."

    target = {"type": "credit" if kind == "credit" else "debit", "amount": amount, "balance": balance, "date": date}

    return {"input": sms, "output": json.dumps(target)}

with OUT.open("w", encoding="utf-8") as f:
    for i in range(N):
        f.write(json.dumps(make_row(i)) + "\n")

print(f"Wrote {N} rows to {OUT}")