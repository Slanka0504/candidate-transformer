# services/validator.py

from models.validation_report import ValidationReport


class Validator:
    """
    Validates the projected output.
    """

    def __init__(self, config):

        self.config = config

    def validate(self, output):

        report = ValidationReport()

        for field in self.config["fields"]:

            output_name = field["output"]

            required = field.get("required", False)

            value = output.get(output_name)

            if isinstance(value, dict):

                value = value["value"]

            if required:

                if value in (None, "", [], {}):

                    report.valid = False

                    report.errors.append(

                        f"{output_name} is required."

                    )

            else:

                if value in (None, "", [], {}):

                    report.warnings.append(

                        f"{output_name} is empty."

                    )

        return report