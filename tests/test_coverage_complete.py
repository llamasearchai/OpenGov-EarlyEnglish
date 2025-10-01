"""Additional tests to achieve 100% coverage."""

from fastapi.testclient import TestClient

from opengov_english.api.main import app
from opengov_english.core.grammar import Grammar
from opengov_english.core.ipa import IPA
from opengov_english.core.morphology import Morphology
from opengov_english.core.srs import SRS
from opengov_english.core.syllables import Syllables
from opengov_english.core.synonyms import Thesaurus
from opengov_english.core.tokenizer import Tokenizer
from opengov_english.core.vocabulary import Vocabulary
from opengov_english.core.writing import Writing

client = TestClient(app)


def test_tokenizer_empty_text() -> None:
    t = Tokenizer()
    assert t.sentences("") == []


def test_syllables_empty_word() -> None:
    s = Syllables()
    assert s.split("") == []


def test_ipa_fallback() -> None:
    ipa = IPA()
    result = ipa.to_ipa("xyz")
    assert result.startswith("/")
    assert result.endswith("/")


def test_grammar_third_person() -> None:
    g = Grammar()
    assert "goes" in g._third_s_form("go")
    assert "tries" in g._third_s_form("try")
    assert "fixes" in g._third_s_form("fix")


def test_grammar_base_form() -> None:
    g = Grammar()
    assert g._base_form("tries") == "try"
    assert g._base_form("fixes") == "fix"
    assert g._base_form("goes") == "go"


def test_morphology_edge_cases() -> None:
    m = Morphology()
    assert m.noun_lemma("boxes") == "box"
    assert m.noun_lemma("ss") == "ss"
    assert m.verb_lemma("tries") == "try"


def test_srs_all_qualities() -> None:
    srs = SRS()
    srs.add("test1", "Question 1", "Answer 1")
    srs.add("test2", "Question 2", "Answer 2")
    srs.add("test3", "Question 3", "Answer 3")
    srs.add("test4", "Question 4", "Answer 4")

    fail_result = srs.review("test1", "fail")
    assert fail_result.interval == 1

    hard_result = srs.review("test2", "hard")
    assert hard_result.interval >= 1

    good_result = srs.review("test3", "good")
    assert good_result.interval >= 2

    easy_result = srs.review("test4", "easy")
    assert easy_result.interval >= 2


def test_synonyms_no_results() -> None:
    t = Thesaurus()
    assert t.synonyms("nonexistentword") == []
    assert t.antonyms("nonexistentword") == []


def test_vocabulary_frequency_default() -> None:
    v = Vocabulary()
    assert v.frequency_tier("unknownword") == "C"


def test_writing_title_case_edge() -> None:
    w = Writing()
    title = w.title_capitalize("the end of time")
    assert title == "The End of Time"


def test_api_frequency_endpoint() -> None:
    r = client.post("/vocab/frequency", json={"word": "unknownword"})
    assert r.status_code == 200
    assert r.json()["tier"] == "C"


def test_api_synonyms_empty() -> None:
    r = client.post("/vocab/synonyms", json={"word": "unknownword"})
    assert r.status_code == 200
    assert r.json()["synonyms"] == []


def test_api_antonyms_empty() -> None:
    r = client.post("/vocab/antonyms", json={"word": "unknownword"})
    assert r.status_code == 200
    assert r.json()["antonyms"] == []


def test_api_phrasal_empty() -> None:
    r = client.post("/phrasal/suggest", json={"word": "unknownverb"})
    assert r.status_code == 200
    assert r.json()["phrasal"] == []


def test_api_readability() -> None:
    r = client.post("/writing/readability", json={"text": "Simple test. Another test."})
    assert r.status_code == 200
    assert "flesch_reading_ease" in r.json()


def test_api_business_phone() -> None:
    r = client.get("/business/phone")
    assert r.status_code == 200
    assert "intro" in r.json()


def test_api_srs_not_found() -> None:
    r = client.get("/srs/items/nonexistent")
    assert r.status_code == 200
    assert r.json()["error"] == "not_found"


def test_api_chat_endpoint() -> None:
    r = client.post("/chat", json={"utterance": "Hello", "level": "A1", "formal": False})
    assert r.status_code == 200
    assert "english" in r.json()
