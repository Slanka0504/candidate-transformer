# models/match_result.py

from dataclasses import dataclass, field


@dataclass
class MatchResult:
    """
    Result of identity resolution.
    """

    is_match: bool

    score: float

    reasons: list[str] = field(default_factory=list)