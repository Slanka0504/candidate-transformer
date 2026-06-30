# services/scorer.py

import json


class ConfidenceScorer:

    def __init__(self):

        with open(

            "config/confidence.json",

            encoding="utf-8"

        ) as f:

            config = json.load(f)

        self.sources = config["source_scores"]

        self.bonus = config["confirmation_bonus"]

        self.penalty = config["conflict_penalty"]

    def update(self, field):

        if len(field.sources) < 2:

            return field.confidence

        score = field.confidence + self.bonus

        return min(score, 1.0)

    def conflict(self, field):

        field.confidence = max(

            field.confidence - self.penalty,

            0

        )