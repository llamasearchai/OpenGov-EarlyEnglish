class Syllables:
    """Heuristic syllabifier with tiny exception list."""

    EXCEPTIONS = {
        "business": ["bus", "i", "ness"],
        "people": ["peo", "ple"],
        "family": ["fam", "i", "ly"],
        "reading": ["read", "ing"],
        "table": ["ta", "ble"],
        "beautiful": ["beau", "ti", "ful"],
    }

    VOWELS = "aeiouy"

    def split(self, word: str) -> list[str]:
        w = word.lower()
        if w in self.EXCEPTIONS:
            return self.EXCEPTIONS[w]
        syllables: list[str] = []
        if not w:
            return syllables
        cur = w[0]
        for ch in w[1:]:
            if (ch in self.VOWELS) != (cur[-1] in self.VOWELS):
                syllables.append(cur)
                cur = ch
            else:
                cur += ch
        syllables.append(cur)
        if len(syllables) > 1 and all(c not in self.VOWELS for c in syllables[-1]):
            syllables[-2] += syllables[-1]
            syllables.pop()
        return syllables
