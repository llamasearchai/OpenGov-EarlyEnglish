class IPA:
    """Small IPA dictionary + fallback mapping (approximate, US)."""

    IPA_DICT: dict[str, str] = {
        "cat": "/kæt/",
        "dog": "/dɔɡ/",
        "read": "/ɹid/",
        "reads": "/ɹidz/",
        "reading": "/ˈɹidɪŋ/",
        "table": "/ˈteɪbəl/",
        "family": "/ˈfæməli/",
        "people": "/ˈpipəl/",
        "color": "/ˈkʌlər/",
        "center": "/ˈsɛnɾɚ/",
    }

    FALLBACK = {
        "a": "æ",
        "e": "ɛ",
        "i": "ɪ",
        "o": "ɑ",
        "u": "ʌ",
        "c": "k",
        "k": "k",
        "q": "k",
        "x": "ks",
        "y": "j",
        "r": "ɹ",
        "t": "t",
        "d": "d",
        "g": "g",
        "b": "b",
        "p": "p",
        "f": "f",
        "v": "v",
        "s": "s",
        "z": "z",
        "h": "h",
        "l": "l",
        "m": "m",
        "n": "n",
        "w": "w",
    }

    def to_ipa(self, word: str) -> str:
        w = word.lower()
        if w in self.IPA_DICT:
            return self.IPA_DICT[w]
        ipa = "".join(self.FALLBACK.get(ch, ch) for ch in w)
        return f"/{ipa}/"
