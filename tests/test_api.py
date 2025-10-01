from fastapi.testclient import TestClient

from opengov_english.api.main import app

client = TestClient(app)


def test_health() -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_tokenize() -> None:
    r = client.post("/tokenize", json={"text": "He runs. They run."})
    assert r.status_code == 200
    assert "sentences" in r.json()
    assert "words" in r.json()


def test_syllables_ipa_endpoints() -> None:
    r = client.post("/syllables", json={"word": "reading"})
    assert r.status_code == 200
    assert r.json()["syllables"] == ["read", "ing"]

    r2 = client.post("/ipa", json={"word": "cat"})
    assert r2.status_code == 200
    assert r2.json()["ipa"] == "/kæt/"


def test_grammar_vocab_writing() -> None:
    r = client.post("/grammar/check", json={"text": "He go home. They goes."})
    assert r.status_code == 200
    assert len(r.json()["sva_issues"]) >= 2

    r2 = client.post("/vocab/collocations", json={"word": "make"})
    assert r2.status_code == 200
    assert "make sense" in r2.json()["collocations"]

    r3 = client.post(
        "/writing/suggest",
        json={"text": "It was done by the team. They quickly really finished."},
    )
    assert r3.status_code == 200
    assert len(r3.json()["suggestions"]) >= 1
