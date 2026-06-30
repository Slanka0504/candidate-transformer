# services/projector.py

import json


class Projector:
    """
    Projects the internal Candidate model into the
    output schema defined in projection.json.
    """

    def __init__(self, config_path="config/projection.json"):

        with open(config_path, encoding="utf-8") as f:
            self.config = json.load(f)

    def project(self, candidate):

        output = {}

        include_metadata = self.config.get(
            "include_metadata",
            True
        )

        drop_empty = self.config.get(
            "drop_empty",
            False
        )

        for field in self.config["fields"]:

            source_path = field["from"]

            output_name = field["output"]

            default = field.get("default", None)

            value = self.resolve(candidate, source_path)

            # Missing value
            if value is None:
                value = default

            # Skip empty if configured
            if drop_empty and self.is_empty(value):
                continue

            if include_metadata:

                output[output_name] = {

                    "value": value,

                    "confidence":
                        self.resolve_field(candidate, source_path).confidence,

                    "sources":
                        self.resolve_field(candidate, source_path).sources

                }

            else:

                output[output_name] = value

        return output

    def resolve(self, candidate, path):

        """
        Supports

        full_name

        links.github
        """

        parts = path.split(".")

        field = getattr(candidate, parts[0])

        value = field.value

        for key in parts[1:]:

            if isinstance(value, dict):

                value = value.get(key)

            else:

                return None

        return value

    def resolve_field(self, candidate, path):

        """
        Returns the Field object.
        """

        root = path.split(".")[0]

        return getattr(candidate, root)

    def is_empty(self, value):

        return value in (

            None,

            "",

            [],

            {}

        )