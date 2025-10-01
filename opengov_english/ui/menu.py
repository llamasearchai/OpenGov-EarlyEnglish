"""Interactive terminal UI with menu system."""

import sys
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from opengov_english.core.grammar import Grammar
from opengov_english.core.ipa import IPA
from opengov_english.core.morphology import Morphology
from opengov_english.core.phrasal_verbs import PhrasalVerbs
from opengov_english.core.readability import Readability
from opengov_english.core.spelling import Spelling
from opengov_english.core.syllables import Syllables
from opengov_english.core.synonyms import Thesaurus
from opengov_english.core.tokenizer import Tokenizer
from opengov_english.core.vocabulary import Vocabulary
from opengov_english.core.writing import Writing

console = Console()


class MenuUI:
    """Interactive terminal menu for OpenGov-English."""

    def __init__(self) -> None:
        self.running = True
        self.tokenizer = Tokenizer()
        self.syllables = Syllables()
        self.ipa = IPA()
        self.spelling = Spelling()
        self.grammar = Grammar()
        self.vocabulary = Vocabulary()
        self.phrasal = PhrasalVerbs()
        self.writing = Writing()
        self.readability = Readability()
        self.thesaurus = Thesaurus()
        self.morphology = Morphology()

    def show_header(self) -> None:
        """Display application header."""
        console.clear()
        console.print(
            Panel.fit(
                "[bold cyan]OpenGov-English[/bold cyan]\n"
                "[dim]US English Learning Platform[/dim]\n"
                "[dim]v0.1.0 - Nik Jois[/dim]",
                border_style="cyan",
            )
        )
        console.print()

    def show_menu(self) -> None:
        """Display main menu options."""
        table = Table(show_header=False, box=None, padding=(0, 2))
        table.add_column("Option", style="cyan", width=4)
        table.add_column("Feature", style="white")

        menu_items = [
            ("1", "Phonology & IPA"),
            ("2", "Grammar Check"),
            ("3", "Vocabulary & Collocations"),
            ("4", "Writing Assistant"),
            ("5", "Spelling (US/UK)"),
            ("6", "Morphology & Lemmatization"),
            ("7", "All-in-One Analysis"),
            ("0", "Exit"),
        ]

        for option, feature in menu_items:
            table.add_row(option, feature)

        console.print(table)
        console.print()

    def phonology_menu(self) -> None:
        """Handle phonology and IPA features."""
        word = Prompt.ask("[cyan]Enter a word")

        if not word:
            console.print("[yellow]No word entered[/yellow]")
            return

        syllable_parts = self.syllables.split(word)
        ipa_result = self.ipa.to_ipa(word)

        result_table = Table(title=f"Analysis: {word}", show_header=True)
        result_table.add_column("Feature", style="cyan")
        result_table.add_column("Result", style="green")

        result_table.add_row("Syllables", " - ".join(syllable_parts))
        result_table.add_row("IPA", ipa_result)
        result_table.add_row("Count", str(len(syllable_parts)))

        console.print()
        console.print(result_table)

    def grammar_menu(self) -> None:
        """Handle grammar checking."""
        text = Prompt.ask("[cyan]Enter text to check")

        if not text:
            console.print("[yellow]No text entered[/yellow]")
            return

        sva_issues = self.grammar.check_sva(text)
        aspects = self.grammar.aspect_flags(text)

        console.print()
        console.print("[bold]Grammar Analysis:[/bold]")
        console.print()

        if sva_issues:
            console.print("[yellow]Subject-Verb Agreement Issues:[/yellow]")
            for issue in sva_issues:
                console.print(f"  - {issue}")
        else:
            console.print("[green]No SVA issues found[/green]")

        console.print()
        console.print("[bold]Aspect Flags:[/bold]")
        for aspect, present in aspects.items():
            status = "[green]Yes[/green]" if present else "[dim]No[/dim]"
            console.print(f"  {aspect.capitalize()}: {status}")

    def vocabulary_menu(self) -> None:
        """Handle vocabulary and collocations."""
        word = Prompt.ask("[cyan]Enter a word")

        if not word:
            console.print("[yellow]No word entered[/yellow]")
            return

        collocs = self.vocabulary.collocations(word)
        freq = self.vocabulary.frequency_tier(word)
        phrasals = self.phrasal.suggest(word)
        syns = self.thesaurus.synonyms(word)
        ants = self.thesaurus.antonyms(word)

        console.print()
        result_table = Table(title=f"Vocabulary: {word}", show_header=True)
        result_table.add_column("Category", style="cyan")
        result_table.add_column("Results", style="white")

        result_table.add_row("Frequency Tier", freq)
        result_table.add_row("Collocations", ", ".join(collocs) if collocs else "[dim]None[/dim]")
        result_table.add_row(
            "Phrasal Verbs", ", ".join(phrasals) if phrasals else "[dim]None[/dim]"
        )
        result_table.add_row("Synonyms", ", ".join(syns) if syns else "[dim]None[/dim]")
        result_table.add_row("Antonyms", ", ".join(ants) if ants else "[dim]None[/dim]")

        console.print(result_table)

    def writing_menu(self) -> None:
        """Handle writing assistant."""
        text = Prompt.ask("[cyan]Enter text to analyze")

        if not text:
            console.print("[yellow]No text entered[/yellow]")
            return

        suggestions = self.writing.suggest(text)
        scores = self.readability.scores(text)

        console.print()
        console.print("[bold]Writing Analysis:[/bold]")
        console.print()

        if suggestions:
            console.print("[yellow]Style Suggestions:[/yellow]")
            for suggestion in suggestions:
                console.print(f"  - {suggestion}")
        else:
            console.print("[green]No style issues found[/green]")

        console.print()
        console.print("[bold]Readability Metrics:[/bold]")
        console.print(f"  Flesch Reading Ease: [cyan]{scores['flesch_reading_ease']:.1f}[/cyan]")
        console.print(f"  Flesch-Kincaid Grade: [cyan]{scores['flesch_kincaid_grade']:.1f}[/cyan]")
        console.print(
            f"  Words: [cyan]{int(scores['words'])}[/cyan] | "
            f"Sentences: [cyan]{int(scores['sentences'])}[/cyan] | "
            f"Syllables: [cyan]{int(scores['syllables'])}[/cyan]"
        )

    def spelling_menu(self) -> None:
        """Handle spelling conversion."""
        text = Prompt.ask("[cyan]Enter UK spelling word or text")

        if not text:
            console.print("[yellow]No text entered[/yellow]")
            return

        us_version = self.spelling.to_us(text)

        console.print()
        if us_version != text:
            console.print(f"[green]US Spelling:[/green] {us_version}")
        else:
            console.print(f"[dim]Already US spelling or no conversion needed:[/dim] {text}")

    def morphology_menu(self) -> None:
        """Handle morphology and lemmatization."""
        word = Prompt.ask("[cyan]Enter a word")

        if not word:
            console.print("[yellow]No word entered[/yellow]")
            return

        lemmas = self.morphology.lemma(word)

        console.print()
        result_table = Table(title=f"Lemmatization: {word}", show_header=True)
        result_table.add_column("Type", style="cyan")
        result_table.add_column("Lemma", style="green")

        result_table.add_row("Noun", lemmas["noun"])
        result_table.add_row("Verb", lemmas["verb"])

        console.print(result_table)

    def all_in_one_menu(self) -> None:
        """Comprehensive analysis of text."""
        text = Prompt.ask("[cyan]Enter text for complete analysis")

        if not text:
            console.print("[yellow]No text entered[/yellow]")
            return

        console.print()
        console.print(Panel("[bold]Complete Text Analysis[/bold]", border_style="cyan"))
        console.print()

        tokens = self.tokenizer.sentences(text)
        words = self.tokenizer.words(text)
        sva_issues = self.grammar.check_sva(text)
        suggestions = self.writing.suggest(text)
        scores = self.readability.scores(text)

        console.print(f"[bold]Tokenization:[/bold]")
        console.print(f"  Sentences: [cyan]{len(tokens)}[/cyan]")
        console.print(f"  Words: [cyan]{len(words)}[/cyan]")
        console.print()

        console.print(f"[bold]Grammar:[/bold]")
        if sva_issues:
            console.print(f"  [yellow]Issues found: {len(sva_issues)}[/yellow]")
            for issue in sva_issues[:3]:
                console.print(f"    - {issue}")
        else:
            console.print(f"  [green]No grammar issues[/green]")
        console.print()

        console.print(f"[bold]Style:[/bold]")
        if suggestions:
            for suggestion in suggestions:
                console.print(f"  - {suggestion}")
        else:
            console.print(f"  [green]No style issues[/green]")
        console.print()

        console.print(f"[bold]Readability:[/bold]")
        console.print(f"  Flesch Reading Ease: [cyan]{scores['flesch_reading_ease']:.1f}[/cyan]")
        console.print(f"  Flesch-Kincaid Grade: [cyan]{scores['flesch_kincaid_grade']:.1f}[/cyan]")

    def run(self) -> None:
        """Main application loop."""
        while self.running:
            try:
                self.show_header()
                self.show_menu()

                choice = Prompt.ask(
                    "[cyan]Select an option[/cyan]",
                    choices=["0", "1", "2", "3", "4", "5", "6", "7"],
                )

                console.print()

                if choice == "0":
                    console.print("[green]Thank you for using OpenGov-English![/green]")
                    self.running = False
                elif choice == "1":
                    self.phonology_menu()
                elif choice == "2":
                    self.grammar_menu()
                elif choice == "3":
                    self.vocabulary_menu()
                elif choice == "4":
                    self.writing_menu()
                elif choice == "5":
                    self.spelling_menu()
                elif choice == "6":
                    self.morphology_menu()
                elif choice == "7":
                    self.all_in_one_menu()

                if self.running:
                    console.print()
                    Prompt.ask("[dim]Press Enter to continue[/dim]", default="")

            except KeyboardInterrupt:
                console.print()
                console.print("[yellow]Interrupted by user[/yellow]")
                self.running = False
            except Exception as e:
                console.print(f"[red]Error: {e}[/red]")
                console.print()
                Prompt.ask("[dim]Press Enter to continue[/dim]", default="")


def main() -> None:
    """Entry point for interactive menu."""
    menu = MenuUI()
    menu.run()


if __name__ == "__main__":
    main()
