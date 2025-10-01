class Vocabulary:
    """Collocations and simple frequency tiers."""

    COLLOCS: dict[str, list[str]] = {
        "make": ["make a decision", "make sense", "make money", "make progress"],
        "take": ["take a break", "take part", "take responsibility", "take notes"],
        "have": ["have a look", "have a chance", "have fun", "have an idea"],
        "do": ["do homework", "do business", "do research", "do the dishes"],
    }

    FREQ: dict[str, str] = {
        "the": "A",
        "be": "A",
        "of": "A",
        "and": "A",
        "a": "A",
        "to": "A",
        "people": "B",
        "family": "B",
        "school": "B",
        "synecdoche": "D",
    }

    def collocations(self, word: str) -> list[str]:
        return self.COLLOCS.get(word.lower(), [])

    def frequency_tier(self, word: str) -> str:
        return self.FREQ.get(word.lower(), "C")
