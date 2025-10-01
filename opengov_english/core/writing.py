import regex as re


class Writing:
    """Style suggestions: passive voice, adverb overuse, filler words, Oxford comma, title case."""

    FILLERS = {"really", "very", "actually", "basically", "literally", "just", "quite", "somewhat"}

    def suggest(self, text: str) -> list[str]:
        suggestions: list[str] = []
        if re.search(r"\b(am|is|are|was|were|be|been|being)\s+\w+(ed|en)\b", text.lower()):
            suggestions.append("Consider revising passive voice to active where appropriate.")
        adverbs = re.findall(r"\b\w+ly\b", text.lower())
        if len(adverbs) >= 2:
            suggestions.append(f"Reduce adverb use (-ly): found {len(adverbs)} instances.")
        fillers = [w for w in re.findall(r"\b[a-z]+\b", text.lower()) if w in self.FILLERS]
        if fillers:
            suggestions.append("Remove filler words: " + ", ".join(sorted(set(fillers))))
        if self._needs_oxford_comma(text):
            suggestions.append("Consider using the Oxford comma in lists (A, B, and C).")
        return suggestions

    def _needs_oxford_comma(self, text: str) -> bool:
        """Heuristic: detect list patterns without Oxford comma."""
        return bool(re.search(r",\s+[^,]+\s+and\s+", text) and not re.search(r",\s+and\s+", text))

    def title_capitalize(self, title: str) -> str:
        """Basic US title capitalization: capitalize first/last and content words."""
        small = {
            "a",
            "an",
            "the",
            "and",
            "but",
            "or",
            "for",
            "nor",
            "on",
            "at",
            "to",
            "from",
            "by",
            "of",
            "in",
        }
        words = re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?|[^\s]", title)
        out = []
        for i, w in enumerate(words):
            alpha = re.fullmatch(r"[A-Za-z0-9]+'?[A-Za-z0-9]+|[A-Za-z0-9]+", w)
            if not alpha:
                out.append(w)
                continue
            wl = w.lower()
            if i == 0 or i == len(words) - 1 or wl not in small:
                out.append(w[0].upper() + w[1:].lower())
            else:
                out.append(w.lower())
        return " ".join(out)
