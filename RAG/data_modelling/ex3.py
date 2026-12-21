from dataclasses import dataclass
from typing import Literal, get_args

ChunkingStrategy = Literal["structure", "size"]

@dataclass(frozen=True)
class ChunkingConfig:
    strategy: ChunkingStrategy = "structure"
    max_section_words: int = 300
    window_words: int = 120
    overlap_words: int = 20

    def __post_init__(self) -> None:
        if self.strategy not in get_args(ChunkingStrategy):
            raise ValueError(f"Strategy can only be one of of {get_args(ChunkingStrategy)}")

        if self.max_section_words < 1:
            raise ValueError("max_sections_word can't be less than 1")

        if self.window_words < 1:
            raise ValueError("window_words can't be less than 1")

        if self.overlap_words < 0:
            raise ValueError("overlap_words can't be less than 0")

        if self.overlap_words >= self.window_words:
            raise ValueError("overlap_words can only be less than window_words")


def fails(**kwargs):
    try:
        ChunkingConfig(**kwargs)
    except ValueError as e:
        return str(e)
    return None

assert fails() is None
assert fails(strategy="size", window_words=50, overlap_words=0) is None
assert fails(strategy="banana")
assert fails(max_section_words=0)
assert fails(window_words=0)
assert fails(overlap_words=-1)
assert fails(window_words=20, overlap_words=20)
print("all checks pass")