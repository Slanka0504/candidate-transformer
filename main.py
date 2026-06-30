import json
import logging

from parsers.ats_parser import ATSParser
from parsers.resume_parser import ResumeParser

from services.normalizer import Normalizer
from services.identity import IdentityResolver
from services.merger import Merger
from services.projector import Projector
from services.validator import Validator


logging.basicConfig(

    level=logging.INFO,

    format="%(levelname)s - %(message)s"

)


def main():

    logging.info("Parsing ATS")

    ats = ATSParser().parse(

        "input/ats.json"

    )

    logging.info("Parsing Resume")

    resume = ResumeParser().parse(

        "input/resume.pdf"

    )

    logging.info("Normalizing")

    normalizer = Normalizer()

    ats = normalizer.normalize(ats)

    resume = normalizer.normalize(resume)

    logging.info("Resolving Identity")

    resolver = IdentityResolver()

    match = resolver.match(

        ats,

        resume

    )

    logging.info(

        f"Match Score : {match.score}"

    )

    for reason in match.reasons:

        logging.info(reason)

    if not match.is_match:

        print("\nCandidates do not match.")

        return

    logging.info("Merging")

    merged = Merger().merge(

        ats,

        resume

    )

    logging.info("Projecting")

    projector = Projector()

    output = projector.project(

        merged

    )

    logging.info("Validating")

    validator = Validator(

        projector.config

    )

    report = validator.validate(

        output

    )

    if not report.valid:

        print("\nValidation Failed\n")

        for error in report.errors:

            print("ERROR:", error)

        return

    print("\nWarnings")

    if report.warnings:

        for warning in report.warnings:

            print("-", warning)

    else:

        print("None")

    with open(

        "output/candidate.json",

        "w",

        encoding="utf-8"

    ) as f:

        json.dump(

            output,

            f,

            indent=4

        )

    print("\nPipeline Completed Successfully.")

    print("Output written to output/candidate.json")


if __name__ == "__main__":

    main()