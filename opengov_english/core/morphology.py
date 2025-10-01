class Morphology:
    """Very simple lemmatizer for nouns (plural->singular) and verbs (3sg->base)."""

    def noun_lemma(self, word: str) -> str:
        w = word.lower()
        if w.endswith("ies") and len(w) > 3:
            return w[:-3] + "y"
        if w.endswith(("ses", "xes", "zes", "ches", "shes")):
            return w[:-2]
        if w.endswith("s") and not w.endswith("ss"):
            return w[:-1]
        return w

    def verb_lemma(self, word: str) -> str:
        w = word.lower()
        if w.endswith("ies") and len(w) > 3:
            return w[:-3] + "y"
        if w.endswith("es") and any(
            w.endswith(x) for x in ("ses", "shes", "ches", "xes", "zes", "oes")
        ):
            return w[:-2]
        if w.endswith("s"):
            return w[:-1]
        return w

    def lemma(self, word: str) -> dict[str, str]:
        return {"noun": self.noun_lemma(word), "verb": self.verb_lemma(word)}
