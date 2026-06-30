from parsers.resume_parser import ResumeParser

from services.normalizer import Normalizer
from services.projector import Projector


parser = ResumeParser()

candidate = parser.parse(
    "input/resume.pdf"
)

candidate = Normalizer().normalize(candidate)

projector = Projector()

output = projector.project(candidate)

print(output)