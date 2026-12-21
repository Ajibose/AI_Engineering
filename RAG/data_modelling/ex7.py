from pydantic import BaseModel, Field, field_validator, ValidationError

class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)

    @field_validator("question")
    @classmethod
    def check_question(cls, question: str) -> str:
        if question.strip() == "":
            raise ValueError("Question can't contain only spaces")

        return question


def rejected(data):
    try:
        AskRequest.model_validate(data)
    except ValidationError:
        return True
    return False

assert AskRequest.model_validate({"question": "How much paternity leave do I get?"}).question == "How much paternity leave do I get?"
assert AskRequest.model_validate({"question": "  Hi  "}).question == "  Hi  "
assert rejected({})
assert rejected({"question": None})
assert rejected({"question": 42})
assert rejected({"question": ""})
assert rejected({"question": "   "})
assert rejected({"question": "a" * 1001})
assert not rejected({"question": "a" * 1000})
print("all checks pass")