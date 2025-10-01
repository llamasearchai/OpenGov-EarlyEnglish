from fastapi.testclient import TestClient

from opengov_english.api.main import app
from opengov_english.core.readability import Readability
from opengov_english.core.spelling import Spelling
from opengov_english.core.srs import SRS

client = TestClient(app)


def test_readability_module() -> None:
    r = Readability().scores("This is a simple sentence. This is another sentence.")
    assert "flesch_reading_ease" in r and "flesch_kincaid_grade" in r


def test_spelling_module() -> None:
    s = Spelling()
    assert s.to_us("colour") == "color"


def test_srs_module() -> None:
    srs = SRS()
    srs.add("id1", "make (past)?", "made")
    it2 = srs.review("id1", "good")
    assert it2.interval >= 2


def test_spelling_api() -> None:
    r = client.post("/spelling/us", json={"word": "colour"})
    assert r.status_code == 200
    assert r.json()["us_spelling"] == "color"


def test_business_culture_api() -> None:
    r = client.post("/business/template", json={"purpose": "meeting"})
    assert r.status_code == 200 and "subject" in r.json()
    r2 = client.get("/culture/holidays")
    assert r2.status_code == 200 and "Thanksgiving" in r2.json()


def test_srs_api() -> None:
    add = client.post("/srs/items", json={"id": "n1", "prompt": "color (UK)?", "answer": "colour"})
    assert add.status_code == 200
    rev = client.post("/srs/review", json={"id": "n1", "quality": "good"})
    assert rev.status_code == 200
    assert rev.json()["interval"] >= 2
