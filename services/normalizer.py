import json


class Normalizer:

    def __init__(self):

        with open(
            "config/skills.json",
            encoding="utf-8"
        ) as f:

            config = json.load(f)

        self.aliases = config["aliases"]

    def normalize(self, candidate):

        candidate.full_name.value = self.normalize_name(
            candidate.full_name.value
        )

        candidate.emails.value = self.normalize_emails(
            candidate.emails.value
        )

        candidate.phones.value = self.normalize_phones(
            candidate.phones.value
        )

        candidate.skills.value = self.normalize_skills(
            candidate.skills.value
        )

        candidate.links.value = self.normalize_links(
            candidate.links.value
        )

        return candidate

    ################################################

    def normalize_name(self, name):

        return " ".join(

            word.capitalize()

            for word in name.split()

        )

    ################################################

    def normalize_emails(self, emails):

        return sorted({

            email.strip().lower()

            for email in emails

            if email

        })

    ################################################

    def normalize_phones(self, phones):

        normalized = []

        for phone in phones:

            digits = "".join(

                filter(str.isdigit, phone)

            )

            if len(digits) == 10:

                digits = "+91" + digits

            elif len(digits) == 12:

                digits = "+" + digits

            normalized.append(digits)

        return sorted(set(normalized))

    ################################################

    def normalize_skills(self, skills):

        normalized = []

        for skill in skills:

            canonical = self.aliases.get(

                skill.lower().strip(),

                skill

            )

            normalized.append(canonical)

        return sorted(set(normalized))

    ################################################

    def normalize_links(self, links):

        normalized = {}

        for key, value in links.items():

            normalized[key] = value.strip().rstrip("/")

        return normalized