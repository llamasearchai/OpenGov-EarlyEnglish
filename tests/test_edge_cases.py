"""Tests for edge cases and uncovered code paths."""

from fastapi.testclient import TestClient

from opengov_english.api.main import app
from opengov_english.core.culture import Culture
from opengov_english.core.grammar import Grammar
from opengov_english.core.morphology import Morphology
from opengov_english.core.writing import Writing

client = TestClient(app)


def test_culture_etiquette() -> None:
    """Test culture etiquette method."""
    c = Culture()
    etiquette = c.etiquette()
    assert len(etiquette) > 0
    assert isinstance(etiquette[0], str)


def test_grammar_plural_subject_agreement() -> None:
    """Test grammar checks for plural subjects."""
    g = Grammar()
    issues = g.check_sva("They goes to the store.")
    assert any("They goes" in issue for issue in issues)


def test_grammar_base_form_edge_cases() -> None:
    """Test base form conversion edge cases."""
    g = Grammar()
    assert g._base_form("does") == "do"
    assert g._base_form("watches") == "watch"


def test_morphology_noun_lemma_edge_cases() -> None:
    """Test noun lemma edge cases."""
    m = Morphology()
    assert m.noun_lemma("foxes") == "fox"
    assert m.noun_lemma("taxes") == "tax"
    assert m.noun_lemma("cats") == "cat"


def test_morphology_verb_lemma_edge_cases() -> None:
    """Test verb lemma edge cases."""
    m = Morphology()
    assert m.verb_lemma("watches") == "watch"
    assert m.verb_lemma("does") == "do"


def test_writing_no_oxford_comma() -> None:
    """Test writing when Oxford comma is used."""
    w = Writing()
    # Text with Oxford comma already
    suggestions = w.suggest("We invited the president, the vice president, and the treasurer.")
    assert not any("Oxford" in s for s in suggestions)


def test_writing_title_case_punctuation() -> None:
    """Test title case with punctuation."""
    w = Writing()
    title = w.title_capitalize("the end: a story of time")
    assert "The End" in title


def test_api_culture_etiquette_endpoint() -> None:
    """Test culture etiquette endpoint."""
    r = client.get("/culture/etiquette")
    assert r.status_code == 200
    etiquette = r.json()
    assert isinstance(etiquette, list)
    assert len(etiquette) > 0


def test_api_srs_get_existing() -> None:
    """Test SRS get endpoint with existing item."""
    # First add an item
    add_resp = client.post(
        "/srs/items", json={"id": "test_get", "prompt": "Test question", "answer": "Test answer"}
    )
    assert add_resp.status_code == 200

    # Now get it
    get_resp = client.get("/srs/items/test_get")
    assert get_resp.status_code == 200
    data = get_resp.json()
    assert data["id"] == "test_get"
    assert data["prompt"] == "Test question"


def test_api_business_follow_up_template() -> None:
    """Test business template with follow_up purpose."""
    r = client.post("/business/template", json={"purpose": "follow_up"})
    assert r.status_code == 200
    template = r.json()
    assert "subject" in template
    assert "follow" in template["subject"].lower()
