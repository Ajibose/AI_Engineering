import json
from datetime import date

ALLOWED_TYPES = {"debit", "credit"}
REQUIRED = {"type", "amount", "balance", "date"}

def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)

def check_contract(text):
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as err:
        return [f"not JSON: {err.msg}"]

    if not isinstance(obj, dict):
        return ["top level must be an object"]

    errors = []
    missing = REQUIRED - set(obj)
    extra = set(obj) - REQUIRED
    if missing:
        errors.append(f"missing keys: {sorted(missing)}")

    if extra:
        errors.append(f"extra keys: {sorted(extra)}")

    if obj.get("type") not in ALLOWED_TYPES:
        errors.append("type must be debit or credit")

    amount = obj.get("amount")
    if not is_number(amount) or amount <= 0:
        errors.append("amount must be positive number")

    balance = obj.get("balance")
    if balance is not None and not is_number(balance):
        errors.append("balance must be a number or null")

    try:
        date.fromisoformat(str(obj.get("date")))
    except ValueError:
        errors.append("date must be YYYY-MM-DD")

    return errors


if __name__ == "__main__":
    good = '{"type": "debit", "amount": 1250.0, "balance": 8430.75, "date": "2024-05-03"}'
    print(check_contract(good))
    print(check_contract("Sure! Here is the JSON:"))