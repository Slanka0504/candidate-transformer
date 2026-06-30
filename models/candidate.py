from models.field import Field


class Candidate:

    def __init__(self):

        self.full_name = Field()

        self.emails = Field([])

        self.phones = Field([])

        self.location = Field()

        self.headline = Field()

        self.skills = Field([])

        self.years_experience = Field(0)

        self.education = Field([])

        self.experience = Field([])

        self.links = Field({})

        self.certifications = Field([])