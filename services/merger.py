# services/merger.py

import json

from copy import deepcopy

from services.scorer import ConfidenceScorer


class Merger:

    def __init__(self):

        with open(

            "config/merge.json",

            encoding="utf-8"

        ) as f:

            self.rules = json.load(f)

        self.scorer = ConfidenceScorer()

    def merge(self, primary, secondary):

        merged = deepcopy(primary)

        for field_name, rule in self.rules.items():

            left = getattr(merged, field_name)

            right = getattr(secondary, field_name)

            strategy = rule["strategy"]

            getattr(self, strategy)(left, right)

        return merged
    def union(self, left, right):

        left_values = left.value if left.value else []

        right_values = right.value if right.value else []

        left.value = sorted(

            set(left_values)

            |

            set(right_values)

        )

        left.sources = sorted(

            set(left.sources)

            |

            set(right.sources)

        )

        left.confidence = self.scorer.update(left)
    def longest(self, left, right):

        if len(str(right.value)) > len(str(left.value)):

            left.value = right.value

        left.sources = sorted(

            set(left.sources)

            |

            set(right.sources)

        )

        left.confidence = self.scorer.update(left)
    def prefer_primary(self, left, right):

        if not left.value:

            left.value = right.value

        left.sources = sorted(

            set(left.sources)

            |

            set(right.sources)

        )

        left.confidence = self.scorer.update(left)
    def maximum(self, left, right):

        left.value = max(

            left.value,

            right.value

        )

        left.sources = sorted(

            set(left.sources)

            |

            set(right.sources)

        )

        left.confidence = self.scorer.update(left)
    def merge_dict(self, left, right):

        merged = left.value.copy()

        merged.update(right.value)

        left.value = merged

        left.sources = sorted(

            set(left.sources)

            |

            set(right.sources)

        )

        left.confidence = self.scorer.update(left)
        