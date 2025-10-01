class Thesaurus:
    """Tiny synonym/antonym dictionary (demo)."""

    SYN: dict[str, list[str]] = {
        "happy": ["glad", "joyful", "content", "pleased"],
        "big": ["large", "huge", "enormous", "massive"],
        "small": ["tiny", "little", "miniature", "compact"],
        "help": ["assist", "support", "aid"],
        "make": ["create", "produce", "build", "form"],
    }
    ANT: dict[str, list[str]] = {
        "happy": ["sad", "unhappy", "miserable"],
        "big": ["small", "tiny", "little"],
        "fast": ["slow", "sluggish"],
        "increase": ["decrease", "reduce"],
    }

    def synonyms(self, word: str) -> list[str]:
        return self.SYN.get(word.lower(), [])

    def antonyms(self, word: str) -> list[str]:
        return self.ANT.get(word.lower(), [])
