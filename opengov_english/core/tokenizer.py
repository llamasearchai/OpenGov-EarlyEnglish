import regex as re


class Tokenizer:
    """Simple sentence/word tokenizer with contraction handling."""

    SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")
    WORD_SPLIT = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?|[0-9]+|[^\sA-Za-z0-9]")

    def sentences(self, text: str) -> list[str]:
        text = text.strip()
        if not text:
            return []
        return self.SENT_SPLIT.split(text)

    def words(self, text: str) -> list[str]:
        return self.WORD_SPLIT.findall(text)
