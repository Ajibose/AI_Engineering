INSTRUCTION = (
    "Extract the fields as JSON with keys type, amount, balance, date. "
    "type is debit or credit. date is YYYY-MM-DD. "
    "Use null for balance if it is not in the SMS. "
    "Reply with JSON only"
)

def to_row(r):
    return {
        "prompt": [{"role": "user", "content": f"{INSTRUCTION}\n\nSMS: {r['sms']}"}],
        "completion": [{"role": "assistant", "content": r["json"]}],
    }