from models.candidate import Candidate
from models.match_result import MatchResult
from models.validation_report import ValidationReport

candidate = Candidate()

candidate.full_name.value = "Sanjana Lanka"
candidate.full_name.confidence = 0.95
candidate.full_name.add_source("ATS")

print(candidate)

match = MatchResult(
    is_match=True,
    score=1.0,
    reasons=["Email matched"]
)

print(match)

report = ValidationReport(
    valid=False,
    errors=["Email missing"],
    warnings=["Phone missing"]
)

print(report)