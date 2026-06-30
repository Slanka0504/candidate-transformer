import json
import re
import pdfplumber

from models.candidate import Candidate
from parsers.base_parser import BaseParser


class ResumeParser(BaseParser):

    SOURCE = "Resume"

    SECTION_HEADERS = [
        "summary",
        "profile",
        "education",
        "experience",
        "professional experience",
        "work experience",
        "projects",
        "skills",
        "technical skills",
        "certifications",
        "achievements"
    ]

    def __init__(self):

        with open("config/skills.json", encoding="utf-8") as f:
            config = json.load(f)

        self.SKILLS = set(config["known_skills"])
        self.ALIASES = config["aliases"]

    ##########################################################
    # MAIN PARSER
    ##########################################################

    def parse(self, path):

        text = self.extract_text(path)

        sections = self.split_sections(text)

        candidate = Candidate()

        self.fill_field(
            candidate.full_name,
            self.extract_name(text),
            0.90
        )

        self.fill_field(
            candidate.emails,
            self.extract_emails(text),
            1.0
        )

        self.fill_field(
            candidate.phones,
            self.extract_phones(text),
            1.0
        )

        self.fill_field(
            candidate.skills,
            self.extract_skills(sections),
            0.85
        )

        self.fill_field(
            candidate.education,
            self.extract_education(sections),
            0.80
        )

        self.fill_field(
            candidate.experience,
            self.extract_experience(sections),
            0.80
        )

        self.fill_field(
            candidate.certifications,
            self.extract_certifications(sections),
            0.80
        )

        self.fill_field(
            candidate.headline,
            self.extract_headline(sections),
            0.75
        )

        candidate.links.value = self.extract_links(text)
        candidate.links.sources = [self.SOURCE]
        candidate.links.confidence = 0.95

        return candidate

    ##########################################################
    # PDF
    ##########################################################

    def extract_text(self, path):

        text = ""

        with pdfplumber.open(path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text

    ##########################################################
    # SECTION SPLITTER
    ##########################################################

    def split_sections(self, text):

        sections = {}

        current = "header"

        sections[current] = []

        for line in text.splitlines():

            clean = line.strip()

            if not clean:
                continue

            lower = clean.lower()

            if lower in self.SECTION_HEADERS:

                current = lower
                sections[current] = []
                continue

            sections.setdefault(current, []).append(clean)

        return sections

    ##########################################################
    # NAME
    ##########################################################

    def extract_name(self, text):

        for line in text.splitlines():

            line = line.strip()

            if line:

                return line

        return ""

    ##########################################################
    # EMAIL
    ##########################################################

    def extract_emails(self, text):

        return re.findall(
            r'[\w\.-]+@[\w\.-]+\.\w+',
            text
        )

    ##########################################################
    # PHONE
    ##########################################################

    def extract_phones(self, text):

        return re.findall(
            r'(?:\+91[- ]?)?\d{10}',
            text
        )

    ##########################################################
    # LINKS
    ##########################################################

    def extract_links(self, text):

        links = {}

        linkedin = re.search(
            r'https?://(?:www\.)?linkedin\.com/[^\s]+',
            text,
            re.IGNORECASE
        )

        github = re.search(
            r'https?://(?:www\.)?github\.com/[^\s]+',
            text,
            re.IGNORECASE
        )

        if linkedin:
            links["linkedin"] = linkedin.group()

        if github:
            links["github"] = github.group()

        return links

    ##########################################################
    # HEADLINE
    ##########################################################

    def extract_headline(self, sections):

        summary = sections.get("summary")

        if summary:
            return " ".join(summary)

        profile = sections.get("profile")

        if profile:
            return " ".join(profile)

        return ""

    ##########################################################
    # SKILLS
    ##########################################################

    def extract_skills(self, sections):

        search_text = " ".join(
            sections.get("skills", [])
        )

        if not search_text.strip():

            search_text = " ".join(

                line

                for lines in sections.values()

                for line in lines

            )

        search_text = search_text.lower()

        found = set()

        for skill in self.SKILLS:

            if skill.lower() in search_text:

                found.add(skill)

        for alias in self.ALIASES:

            if alias.lower() in search_text:

                found.add(alias)

        return sorted(found)

    ##########################################################
    # EDUCATION
    ##########################################################

    def extract_education(self, sections):

        education = []

        for section in [

            "education"

        ]:

            education.extend(

                sections.get(section, [])

            )

        return education

    ##########################################################
    # EXPERIENCE
    ##########################################################

    def extract_experience(self, sections):

        experience = []

        for section in [

            "experience",

            "professional experience",

            "work experience"

        ]:

            experience.extend(

                sections.get(section, [])

            )

        return experience

    ##########################################################
    # CERTIFICATIONS
    ##########################################################

    def extract_certifications(self, sections):

        certs = []

        certs.extend(

            sections.get(

                "certifications",

                []

            )

        )

        return certs