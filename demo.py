#!/usr/bin/env python3
"""Demo script to showcase OpenGov-English features."""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from opengov_english.core.grammar import Grammar
from opengov_english.core.ipa import IPA
from opengov_english.core.readability import Readability
from opengov_english.core.syllables import Syllables
from opengov_english.core.vocabulary import Vocabulary
from opengov_english.core.writing import Writing

console = Console()


def demo_all_features() -> None:
    """Demonstrate all features of OpenGov-English."""
    console.clear()
    console.print(
        Panel.fit(
            "[bold cyan]OpenGov-English Demo[/bold cyan]\n"
            "[dim]AI-Powered US English Learning Platform[/dim]",
            border_style="cyan",
        )
    )
    console.print()

    # 1. Phonology Demo
    console.print("[bold]1. Phonology & IPA[/bold]")
    word = "beautiful"
    s = Syllables()
    ipa = IPA()
    syllables = s.split(word)
    pronunciation = ipa.to_ipa(word)

    result_table = Table(show_header=True)
    result_table.add_column("Word", style="cyan")
    result_table.add_column("Syllables", style="green")
    result_table.add_column("IPA", style="yellow")
    result_table.add_row(word, " - ".join(syllables), pronunciation)
    console.print(result_table)
    console.print()

    # 2. Grammar Demo
    console.print("[bold]2. Grammar Check[/bold]")
    text = "He go to school every day. They goes home."
    g = Grammar()
    issues = g.check_sva(text)

    if issues:
        for issue in issues:
            console.print(f"  [yellow]Issue:[/yellow] {issue}")
    console.print()

    # 3. Vocabulary Demo
    console.print("[bold]3. Vocabulary & Collocations[/bold]")
    v = Vocabulary()
    word_check = "make"
    collocs = v.collocations(word_check)
    freq = v.frequency_tier(word_check)

    console.print(f"  Word: [cyan]{word_check}[/cyan]")
    console.print(f"  Frequency Tier: [green]{freq}[/green]")
    console.print(f"  Collocations: {', '.join(collocs)}")
    console.print()

    # 4. Writing Analysis Demo
    console.print("[bold]4. Writing Analysis[/bold]")
    writing_text = "It was completed by the team. They really quickly finished it."
    w = Writing()
    r = Readability()

    suggestions = w.suggest(writing_text)
    scores = r.scores(writing_text)

    console.print("  [dim]Text:[/dim] " + writing_text)
    console.print()
    console.print("  [yellow]Style Suggestions:[/yellow]")
    for suggestion in suggestions:
        console.print(f"    - {suggestion}")
    console.print()
    console.print(f"  [cyan]Flesch Reading Ease:[/cyan] {scores['flesch_reading_ease']:.1f}")
    console.print(f"  [cyan]Flesch-Kincaid Grade:[/cyan] {scores['flesch_kincaid_grade']:.1f}")
    console.print()

    # Summary
    console.print(
        Panel(
            "[bold green]Demo Complete![/bold green]\n\n"
            "Use [cyan]opengov-english menu[/cyan] to launch the interactive UI\n"
            "Or use individual CLI commands like:\n"
            "  [dim]opengov-english syllables <word>[/dim]\n"
            "  [dim]opengov-english grammar <text>[/dim]\n"
            "  [dim]opengov-english writing <text>[/dim]",
            border_style="green",
        )
    )


if __name__ == "__main__":
    demo_all_features()
