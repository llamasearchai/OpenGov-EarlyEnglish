import regex as re

from opengov_english.core.syllables import Syllables


class Readability:
    """Compute readability metrics: Flesch Reading Ease and Flesch-Kincaid Grade Level."""

    def _count_sentences(self, text: str) -> int:
        sentences = re.split(r"[.!?]+", text.strip())
        count = len([s for s in sentences if s.strip()])
        return max(count, 1)

    def _count_words(self, text: str) -> int:
        words = re.findall(r"[A-Za-z]+'?[A-Za-z]+|[A-Za-z]+", text)
        return max(len(words), 1)

    def _count_syllables(self, text: str) -> int:
        syl = Syllables()
        words = re.findall(r"[A-Za-z]+'?[A-Za-z]+|[A-Za-z]+", text)
        total = 0
        for w in words:
            parts = syl.split(w)
            total += max(len(parts), 1)
        return max(total, 1)

    def scores(self, text: str) -> dict[str, float]:
        sents = self._count_sentences(text)
        words = self._count_words(text)
        sylls = self._count_syllables(text)

        reading_ease = 206.835 - 1.015 * (words / sents) - 84.6 * (sylls / words)
        fk_grade = 0.39 * (words / sents) + 11.8 * (sylls / words) - 15.59

        return {
            "sentences": float(sents),
            "words": float(words),
            "syllables": float(sylls),
            "flesch_reading_ease": float(reading_ease),
            "flesch_kincaid_grade": float(fk_grade),
        }
