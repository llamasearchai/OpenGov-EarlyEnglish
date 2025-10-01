class Spelling:
    """US vs UK spelling suggestions."""

    UK_TO_US: dict[str, str] = {
        "colour": "color",
        "favourite": "favorite",
        "centre": "center",
        "theatre": "theater",
        "organisation": "organization",
        "realise": "realize",
        "travelling": "traveling",
        "defence": "defense",
        "licence": "license",
    }

    def to_us(self, word: str) -> str:
        return self.UK_TO_US.get(word.lower(), word)
