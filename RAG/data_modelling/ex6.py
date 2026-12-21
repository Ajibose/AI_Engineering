from dataclasses import asdict, dataclass, replace


@dataclass(frozen=True)
class ChunkingConfig:
    strategy: str = "structure"
    window_words: int = 120
    overlap_words: int = 20

    def __post_init__(self):
        if self.overlap_words >= self.window_words:
            raise ValueError("overlap_words must be smaller than window_words")


base = ChunkingConfig()
size = replace(base, strategy="size")

print(1, base)
print(2, size)
print(3, base is size)
print(4, asdict(size))
print(5, type(asdict(size)))

d = asdict(base)
d["window_words"] = 10
print(6, d["window_words"], base.window_words)

bad = replace(base, overlap_words=500)
print(7, bad)