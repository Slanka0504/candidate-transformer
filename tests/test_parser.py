from parsers.resume_parser import ResumeParser
from parsers.ats_parser import ATSParser


def test_resume():

    parser = ResumeParser()

    candidate = parser.parse(
        "input/resume.pdf"
    )

    print(candidate)


def test_ats():

    parser = ATSParser()

    candidate = parser.parse(
        "input/ats.json"
    )

    print(candidate)


if __name__ == "__main__":

    test_resume()

    test_ats()