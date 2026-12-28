import json
import random
from datetime import date, timedelta

SEED = 42
OUT_PATH = "sms_alerts.jsonl"

ANCHORS = [
    ("Debit of $45.20 at GRO MART on 15/03/2024. Balance $1,203.55.",
        {"type": "debit", "amount": 45.20, "balance": 1203.55, "date": "2024-03-15"}),
    ("Credit of 1,250.00 received on 2024-03-16. New balance 2,453.55.",
        {"type": "credit", "amount": 1250.00, "balance": 2453.55, "date": "2024-03-16"}),
]

MERCHANTS = ["GRO MART", "CITY FUEL", "BOOK NOOK", "METRO RAIL"]

# (type, sentence pattern, date style)
TEMPLATES = [
    ("debit", "Debit of ${amount} at {merchant} on {date}. Balance ${balance}.", "dmy"),
    ("debit", "Card payment {amount} USD to {merchant} {date}. Avail bal {balance}.", "dmon"),
    ("credit", "Credit of {amount} received on {date}. New balance {balance}.", "iso"),
    ("credit", "Salary deposit {amount} posted {date}. Balance {balance} USD.", "dmon"),
]

ROWS_PER_TEMPLATE = 3

def render_date(d, style):
    if style == "dmy":
        return d.strftime("%d/%m/%Y")

    if style == "dmon":
        return d.strftime("%d %b %Y")

    return d.isoformat()

def make_rows(rng):
    rows = []

    for kind, pattern, style in TEMPLATES:
        for _ in range(ROWS_PER_TEMPLATE):
            amount = round(rng.uniform(5, 500), 2)
            balance = round(rng.uniform(100, 5000), 2)
            d = date(2024, 1, 1) + timedelta(days=rng.randint(0, 365))

            text = pattern.format(
                amount=f"{amount:,.2f}",
                balance=f"{balance:,.2f}",
                merchant=rng.choice(MERCHANTS),
                date=render_date(d, style)
            )

            output = {"type": kind, "amount": amount,
                        "balance": balance, "date": d.isoformat()}

            rows.append({"sms": text, "output": output})

    return rows

def build():
    rng = random.Random(SEED)
    rows = [{"sms": s, "output": o} for s, o in ANCHORS]
    rows += make_rows(rng)
    return rows


def main():
    rows = build()
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")

    print(f"wrote {len(rows)} rows to {OUT_PATH}")
    print("same seed gives same rows:", build() == build())
    for row in rows[:2]:
        print(json.dumps(row))

if __name__ == "__main__":
    main()