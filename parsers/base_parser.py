# parsers/base_parser.py

from abc import ABC, abstractmethod
from models.candidate import Candidate


class BaseParser(ABC):
    """
    Base class for all input parsers.
    Every parser returns a canonical Candidate object.
    """

    SOURCE = "Unknown"

    @abstractmethod
    def parse(self, path: str) -> Candidate:
        pass

    def fill_field(self, field, value, confidence=0.8):
        """
        Helper to populate a Field object.
        """

        field.value = value
        field.confidence = confidence
        field.add_source(self.SOURCE)