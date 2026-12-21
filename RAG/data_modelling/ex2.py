from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class ChunkingConfig:
    strategy: Literal["structure", "size"] = "structure"


print(ChunkingConfig(strategy="banana"))