from opengov_english.core.ipa import IPA
from opengov_english.core.syllables import Syllables


def test_syllables_basic() -> None:
    s = Syllables()
    assert s.split("reading") == ["read", "ing"]
    assert len(s.split("family")) >= 2


def test_ipa_basic() -> None:
    ipa = IPA()
    assert ipa.to_ipa("cat") == "/kæt/"
    assert ipa.to_ipa("color").startswith("/")
