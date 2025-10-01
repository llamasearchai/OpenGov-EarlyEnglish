import json

from typer.testing import CliRunner

from opengov_english.cli import app

runner = CliRunner()


def test_tokenize_command() -> None:
    result = runner.invoke(app, ["tokenize", "Hello world. How are you?"])
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "sentences" in data
    assert "words" in data


def test_syllables_command() -> None:
    result = runner.invoke(app, ["syllables", "beautiful"])
    assert result.exit_code == 0
    assert "beau" in result.stdout


def test_ipa_command() -> None:
    result = runner.invoke(app, ["ipa", "cat"])
    assert result.exit_code == 0
    assert "/kæt/" in result.stdout


def test_grammar_command() -> None:
    result = runner.invoke(app, ["grammar", "He go to school."])
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "sva_issues" in data
    assert len(data["sva_issues"]) > 0


def test_collocations_command() -> None:
    result = runner.invoke(app, ["collocations", "make"])
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "make sense" in data


def test_phrasal_command() -> None:
    result = runner.invoke(app, ["phrasal", "take"])
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "take off" in data


def test_writing_command() -> None:
    result = runner.invoke(
        app, ["writing", "It was completed by the team. They really quickly finished it."]
    )
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert isinstance(data, list)


def test_lemma_command() -> None:
    result = runner.invoke(app, ["lemma", "studies"])
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "noun" in data
    assert "verb" in data


def test_synonyms_command() -> None:
    result = runner.invoke(app, ["synonyms", "happy"])
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "synonyms" in data


def test_antonyms_command() -> None:
    result = runner.invoke(app, ["antonyms", "happy"])
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "antonyms" in data


def test_help_command() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "OpenGov-English CLI" in result.stdout
