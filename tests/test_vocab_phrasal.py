from opengov_english.core.phrasal_verbs import PhrasalVerbs
from opengov_english.core.vocabulary import Vocabulary
from opengov_english.core.writing import Writing


def test_collocations_phrasal() -> None:
    v = Vocabulary()
    pv = PhrasalVerbs()
    assert "make sense" in v.collocations("make")
    assert "take off" in pv.suggest("take")


def test_writing_suggestions() -> None:
    w = Writing()
    hints = w.suggest("It was completed by the team. They really quickly finished it.")
    assert any("passive" in h.lower() for h in hints)
    assert any("adverb" in h.lower() for h in hints)
