# parsers/ats_parser.py

import json

from models.candidate import Candidate
from parsers.base_parser import BaseParser


class ATSParser(BaseParser):

    SOURCE = "ATS"

    def parse(self, path):

        with open(path, encoding="utf-8") as f:
            data = json.load(f)

        candidate = Candidate()

        self.fill_field(
            candidate.full_name,
            data.get("full_name", ""),
            1.0
        )

        self.fill_field(
            candidate.emails,
            data.get("emails", []),
            1.0
        )

        self.fill_field(
            candidate.phones,
            data.get("phones", []),
            1.0
        )

        self.fill_field(
            candidate.location,
            data.get("location", ""),
            0.95
        )

        self.fill_field(
            candidate.headline,
            data.get("headline", ""),
            0.95
        )

        self.fill_field(
            candidate.skills,
            data.get("skills", []),
            1.0
        )

        self.fill_field(
            candidate.years_experience,
            data.get("years_experience", 0),
            0.9
        )

        self.fill_field(
            candidate.education,
            data.get("education", []),
            0.9
        )

        self.fill_field(
            candidate.experience,
            data.get("experience", []),
            0.9
        )

        self.fill_field(
            candidate.certifications,
            data.get("certifications", []),
            0.9
        )

        self.fill_field(
            candidate.links,
            data.get("links", {}),
            1.0
        )

        return candidate