from dataclasses import dataclass

@dataclass(frozen=True)
class Section:
    doc_id: str
    section: str

@dataclass(frozen=True)
class Document:
    doc_id: str
    sections: tuple[Section, ...]

doc = Document("01_annual_leave_policy", (Section("01_annual_leave_policy", "1"),))

print(hash(doc))                                      # line B

doc.doc_id = "something_else"                         # line C