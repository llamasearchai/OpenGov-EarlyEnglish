import regex as re


class Grammar:
    """Basic grammar checks: subject-verb agreement (present simple) and aspect flags."""

    third_singular = {"he", "she", "it", "this", "that", "someone", "anyone", "everyone"}
    plural_subjects = {"they", "we", "you", "these", "those", "people"}

    def check_sva(self, text: str) -> list[str]:
        """Return list of messages about SVA issues found."""
        tokens = re.findall(r"[A-Za-z]+'?[A-Za-z]+|\S", text)
        issues: list[str] = []
        for i in range(len(tokens) - 1):
            subj = tokens[i].lower()
            verb = tokens[i + 1].lower()
            if subj in self.third_singular:
                if re.fullmatch(r"[a-z]+", verb) and not verb.endswith(("s", "es")):
                    issues.append(
                        f"Subject-verb agreement: '{tokens[i]} {tokens[i+1]}' -> '{tokens[i]} {self._third_s_form(verb)}'"
                    )
            if subj in self.plural_subjects:
                if re.fullmatch(r"[a-z]+", verb) and verb.endswith(("s", "es")):
                    issues.append(
                        f"Subject-verb agreement: '{tokens[i]} {tokens[i+1]}' -> '{tokens[i]} {self._base_form(verb)}'"
                    )
        return issues

    def _third_s_form(self, verb: str) -> str:
        if verb.endswith(("s", "sh", "ch", "x", "z", "o")):
            return verb + "es"
        if verb.endswith("y") and verb[-2] not in "aeiou":
            return verb[:-1] + "ies"
        return verb + "s"

    def _base_form(self, verb: str) -> str:
        if verb.endswith("ies"):
            return verb[:-3] + "y"
        if verb.endswith("es") and any(
            verb.endswith(x) for x in ("ses", "shes", "ches", "xes", "zes", "oes")
        ):
            return verb[:-2]
        if verb.endswith("s"):
            return verb[:-1]
        return verb

    def aspect_flags(self, text: str) -> dict[str, bool]:
        """Very rough flags for aspect hints."""
        txt = text.lower()
        return {
            "progressive": bool(re.search(r"\b(am|is|are|was|were)\s+\w+ing\b", txt)),
            "perfect": bool(re.search(r"\b(has|have|had)\s+(been\s+)?\w+(ed|en)\b", txt)),
            "passive": bool(re.search(r"\b(am|is|are|was|were|be|been|being)\s+\w+(ed|en)\b", txt)),
        }
