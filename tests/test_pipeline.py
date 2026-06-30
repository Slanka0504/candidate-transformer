from parsers.resume_parser import ResumeParser
from parsers.ats_parser import ATSParser

from services.normalizer import Normalizer
from services.identity import IdentityResolver

# Parse
resume = ResumeParser().parse("input/resume.pdf")
ats = ATSParser().parse("input/ats.json")

# Normalize
normalizer = Normalizer()

resume = normalizer.normalize(resume)
ats = normalizer.normalize(ats)

# Debug
print("\n========== RESUME ==========")
print("Name:", resume.full_name.value)
print("Email:", resume.emails.value)
print("Phone:", resume.phones.value)

print("\n========== ATS ==========")
print("Name:", ats.full_name.value)
print("Email:", ats.emails.value)
print("Phone:", ats.phones.value)

# Identity Resolution
resolver = IdentityResolver()
match = resolver.match(ats, resume)

print("\n========== MATCH ==========")
print(match)