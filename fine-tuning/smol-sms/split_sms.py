import json

MERCHANTS = ["CORNER MART", "CITY FUEL", "BOOK NOOK", "SUNRISE CAFE", "METRO RAIL"]

def make_record(i):
    family = i % 3
    kind = "debit" if i % 2 == 0 else "credit"

    cents = 1000 + (i * 7919) % 90000
    balance_cents = 50000 + (i *1237) % 90000
    merchant = MERCHANTS[i % len(MERCHANTS)]
    day = 1 + i % 28
    amount = f"{cents // 100}.{cents % 100:02d}"
    balance = f"{balance_cents // 100}.{balance_cents % 100:02d}"
    iso = f"2025-03-{day:02d}"

    if family == 0:
        verb = "debited at" if kind == "debited" else "credited from"
        sms = (f"{kind.capitalize()} alert: USD {amount} {verb} "
                f"{merchant} on {iso}. Balance USD {balance}.")

    elif family == 1:
        past = "charged at" if kind == "debit" else "credited"
        sms = (f"Your account was {past} {amount} USD on "
                f"{day:02d}/03/2025. New balance {balance} USD. "
                f"Merchant: {merchant}.")
    
    else:
        sign = "-"  if kind == "debit" else "+"
        sms = f"[{merchant}] {sign}{amount} | {day} Mar 2025 | bal {balance}"

    target = {"type": kind, "amount": float(amount),
                "balance": float(balance), "date": iso}

    return {"id": i, "family": "ABC"[family],
            "sms": sms, "json": json.dumps(target)}

def split(records):
    pool = [r for r in records if r["family"] != "C"]
    test = [r for r in records if r["family"] == "C"]

    train, val = [], []

    for n, r in enumerate(pool):
        (val if n % 5 == 0 else train).append(r)

    return train, val, test


if __name__ == "__main__":
    records = [make_record(i) for i in range(30)]

    train, val, test = split(records)
    print("train", len(train), "val", len(val), "test", len(test))

    # Leakage check: no test family may appear in train or validation.
    assert(all(r["family"] != "C" for r in train + val))
    assert not {r["id"] for r in train} & {r["id"] for r in test}
    print("Leakage check passed")