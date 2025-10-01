from fastapi.testclient import TestClient

from opengov_english.api.main import app
from opengov_english.core.morphology import Morphology
from opengov_english.core.writing import Writing

client = TestClient(app)


def test_morph_module() -> None:
    m = Morphology()
    lem = m.lemma("studies")
    assert lem["verb"] == "study" or lem["noun"] == "study"


def test_writing_title_case_and_oxford() -> None:
    w = Writing()
    title = w.title_capitalize("a guide to the art of writing")
    assert title.startswith("A Guide")
    hints = w.suggest("We invited the president, the vice president and the treasurer.")
    assert any("Oxford comma" in h for h in hints)


def test_spelling_text_endpoint() -> None:
    r = client.post(
        "/spelling/us_text",
        json={"text": "The colour of the theatre is my favourite."},
    )
    assert r.status_code == 200
    us = r.json()["us_text"]
    assert "color" in us and "theater" in us and "favorite" in us


def test_morph_api() -> None:
    r = client.post("/morph/lemma", json={"word": "goes"})
    assert r.status_code == 200
    assert r.json()["verb"] == "go"
