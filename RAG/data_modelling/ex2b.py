from dataclasses import dataclass
from typing import Literal

from pydantic_settings import BaseSettings

ChunkingStrategy = Literal["structure", "size"]


@dataclass(frozen=True)
class ChunkingConfig:
    strategy: ChunkingStrategy = "structure"

    def __post_init__(self) -> None:
        if self.strategy not in ("structure", "size"):
            raise ValueError(f"unknown chunking strategy: {self.strategy!r}")


class Settings(BaseSettings):
    chunking_strategy: ChunkingStrategy = "structure"