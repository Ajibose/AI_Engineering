from dataclasses import dataclass

@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_id: str
    section: str
    text: str

    @property
    def word_count(self):
        return len(self.text.split())

    @classmethod
    def from_dict(cls, data):
        chunk_id = f"{data["doc_id"]}#{data["section"]}"
        return cls(chunk_id, data["doc_id"], data["section"], data["text"])

record = {
    "doc_id": "08_parental_leave_policy",
    "section": "2",
    "text": "Fathers and partners receive 10 working days of paternity leave at full pay.",
}

chunk = Chunk.from_dict(record)
print(chunk)
print(chunk.word_count)

assert chunk.chunk_id == "08_parental_leave_policy#2"
assert chunk.word_count == 13
assert isinstance(chunk, Chunk)
print("all checks pass")