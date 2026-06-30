# models/field.py

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Field:
    """
    Represents a single canonical field along with
    provenance and confidence information.
    """

    value: Any = None
    confidence: float = 0.0
    sources: list[str] = field(default_factory=list)

    def add_source(self, source: str):
        """Add provenance source if not already present."""
        if source not in self.sources:
            self.sources.append(source)