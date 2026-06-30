# services/identity.py

from models.match_result import MatchResult


class IdentityResolver:

    EMAIL_WEIGHT = 0.5

    PHONE_WEIGHT = 0.3

    NAME_WEIGHT = 0.2

    THRESHOLD = 0.5

    def match(self, first, second):

        score = 0

        reasons = []

        if self.email_match(first, second):

            score += self.EMAIL_WEIGHT

            reasons.append("Matching email")

        if self.phone_match(first, second):

            score += self.PHONE_WEIGHT

            reasons.append("Matching phone")

        if self.name_match(first, second):

            score += self.NAME_WEIGHT

            reasons.append("Matching name")

        return MatchResult(

            is_match=score >= self.THRESHOLD,

            score=round(score, 2),

            reasons=reasons

        )

    def email_match(self, first, second):

        return bool(

            set(first.emails.value)

            &

            set(second.emails.value)

        )

    def phone_match(self, first, second):

        return bool(

            set(first.phones.value)

            &

            set(second.phones.value)

        )

    def name_match(self, first, second):

        return (

            first.full_name.value.lower().strip()

            ==

            second.full_name.value.lower().strip()

        )