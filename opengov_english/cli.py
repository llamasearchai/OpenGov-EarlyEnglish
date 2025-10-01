import json

import typer

from opengov_english.core.grammar import Grammar
from opengov_english.core.ipa import IPA
from opengov_english.core.morphology import Morphology
from opengov_english.core.phrasal_verbs import PhrasalVerbs
from opengov_english.core.syllables import Syllables
from opengov_english.core.synonyms import Thesaurus
from opengov_english.core.tokenizer import Tokenizer
from opengov_english.core.vocabulary import Vocabulary
from opengov_english.core.writing import Writing

app = typer.Typer(help="OpenGov-English CLI")


@app.command()
def tokenize(text: str) -> None:
    """Tokenize text into sentences and words."""
    t = Tokenizer()
    print(json.dumps({"sentences": t.sentences(text), "words": t.words(text)}, indent=2))


@app.command()
def syllables(word: str) -> None:
    """Split a word into syllables."""
    print(Syllables().split(word))


@app.command()
def ipa(word: str) -> None:
    """Get IPA pronunciation for a word."""
    print(IPA().to_ipa(word))


@app.command()
def grammar(text: str) -> None:
    """Check grammar including subject-verb agreement."""
    g = Grammar()
    print(json.dumps({"sva_issues": g.check_sva(text), "aspect": g.aspect_flags(text)}, indent=2))


@app.command()
def collocations(word: str) -> None:
    """Get common collocations for a word."""
    print(json.dumps(Vocabulary().collocations(word), indent=2))


@app.command()
def phrasal(word: str) -> None:
    """Get phrasal verb suggestions."""
    print(json.dumps(PhrasalVerbs().suggest(word), indent=2))


@app.command()
def writing(text: str) -> None:
    """Get writing style suggestions."""
    print(json.dumps(Writing().suggest(text), indent=2))


@app.command()
def lemma(word: str) -> None:
    """Show noun/verb lemmas."""
    print(json.dumps(Morphology().lemma(word), indent=2))


@app.command()
def synonyms(word: str) -> None:
    """Get synonyms for a word."""
    print(json.dumps({"synonyms": Thesaurus().synonyms(word)}, indent=2))


@app.command()
def antonyms(word: str) -> None:
    """Get antonyms for a word."""
    print(json.dumps({"antonyms": Thesaurus().antonyms(word)}, indent=2))


@app.command()
def menu() -> None:
    """Launch interactive terminal UI with menu."""
    from opengov_english.ui.menu import main as menu_main

    menu_main()


if __name__ == "__main__":
    app()
