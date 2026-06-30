# models/validation_report.py

from dataclasses import dataclass, field


@dataclass
class ValidationReport:
    """
    Validation summary for the projected output.
    """

    valid: bool = True

    errors: list[str] = field(default_factory=list)

    warnings: list[str] = field(default_factory=list)