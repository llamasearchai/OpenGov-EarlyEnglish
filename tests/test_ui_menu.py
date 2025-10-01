"""Tests for UI menu components."""

from unittest.mock import MagicMock, patch

import pytest
from rich.console import Console

from opengov_english.ui.menu import MenuUI


@pytest.fixture
def menu_ui() -> MenuUI:
    """Create MenuUI instance for testing."""
    return MenuUI()


def test_menu_ui_initialization(menu_ui: MenuUI) -> None:
    """Test MenuUI initializes correctly."""
    assert menu_ui.running is True
    assert menu_ui.tokenizer is not None
    assert menu_ui.syllables is not None
    assert menu_ui.ipa is not None


def test_show_header(menu_ui: MenuUI) -> None:
    """Test header display."""
    with patch.object(Console, "clear") as mock_clear:
        with patch.object(Console, "print") as mock_print:
            menu_ui.show_header()
            mock_clear.assert_called_once()
            assert mock_print.call_count >= 2


def test_show_menu(menu_ui: MenuUI) -> None:
    """Test menu display."""
    with patch.object(Console, "print") as mock_print:
        menu_ui.show_menu()
        assert mock_print.call_count >= 2


def test_phonology_menu_empty_input(menu_ui: MenuUI) -> None:
    """Test phonology menu with empty input."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value=""):
        with patch.object(Console, "print") as mock_print:
            menu_ui.phonology_menu()
            mock_print.assert_called()


def test_phonology_menu_with_word(menu_ui: MenuUI) -> None:
    """Test phonology menu with valid word."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value="beautiful"):
        with patch.object(Console, "print") as mock_print:
            menu_ui.phonology_menu()
            assert mock_print.call_count >= 2


def test_grammar_menu_empty_input(menu_ui: MenuUI) -> None:
    """Test grammar menu with empty input."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value=""):
        with patch.object(Console, "print") as mock_print:
            menu_ui.grammar_menu()
            mock_print.assert_called()


def test_grammar_menu_with_text(menu_ui: MenuUI) -> None:
    """Test grammar menu with valid text."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value="He go to school."):
        with patch.object(Console, "print") as mock_print:
            menu_ui.grammar_menu()
            assert mock_print.call_count >= 4


def test_vocabulary_menu_empty_input(menu_ui: MenuUI) -> None:
    """Test vocabulary menu with empty input."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value=""):
        with patch.object(Console, "print") as mock_print:
            menu_ui.vocabulary_menu()
            mock_print.assert_called()


def test_vocabulary_menu_with_word(menu_ui: MenuUI) -> None:
    """Test vocabulary menu with valid word."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value="make"):
        with patch.object(Console, "print") as mock_print:
            menu_ui.vocabulary_menu()
            assert mock_print.call_count >= 2


def test_writing_menu_empty_input(menu_ui: MenuUI) -> None:
    """Test writing menu with empty input."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value=""):
        with patch.object(Console, "print") as mock_print:
            menu_ui.writing_menu()
            mock_print.assert_called()


def test_writing_menu_with_text(menu_ui: MenuUI) -> None:
    """Test writing menu with valid text."""
    with patch(
        "opengov_english.ui.menu.Prompt.ask",
        return_value="It was done by them. They really quickly finished it.",
    ):
        with patch.object(Console, "print") as mock_print:
            menu_ui.writing_menu()
            assert mock_print.call_count >= 4


def test_spelling_menu_empty_input(menu_ui: MenuUI) -> None:
    """Test spelling menu with empty input."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value=""):
        with patch.object(Console, "print") as mock_print:
            menu_ui.spelling_menu()
            mock_print.assert_called()


def test_spelling_menu_with_word(menu_ui: MenuUI) -> None:
    """Test spelling menu with valid word."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value="colour"):
        with patch.object(Console, "print") as mock_print:
            menu_ui.spelling_menu()
            assert mock_print.call_count >= 2


def test_morphology_menu_empty_input(menu_ui: MenuUI) -> None:
    """Test morphology menu with empty input."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value=""):
        with patch.object(Console, "print") as mock_print:
            menu_ui.morphology_menu()
            mock_print.assert_called()


def test_morphology_menu_with_word(menu_ui: MenuUI) -> None:
    """Test morphology menu with valid word."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value="studies"):
        with patch.object(Console, "print") as mock_print:
            menu_ui.morphology_menu()
            assert mock_print.call_count >= 2


def test_all_in_one_menu_empty_input(menu_ui: MenuUI) -> None:
    """Test all-in-one menu with empty input."""
    with patch("opengov_english.ui.menu.Prompt.ask", return_value=""):
        with patch.object(Console, "print") as mock_print:
            menu_ui.all_in_one_menu()
            mock_print.assert_called()


def test_all_in_one_menu_with_text(menu_ui: MenuUI) -> None:
    """Test all-in-one menu with valid text."""
    with patch(
        "opengov_english.ui.menu.Prompt.ask", return_value="He go to school. It was done by them."
    ):
        with patch.object(Console, "print") as mock_print:
            menu_ui.all_in_one_menu()
            assert mock_print.call_count >= 8


def test_run_exit_immediately(menu_ui: MenuUI) -> None:
    """Test run method exits on choice 0."""
    with patch("opengov_english.ui.menu.Prompt.ask", side_effect=["0"]):
        with patch.object(Console, "clear"):
            with patch.object(Console, "print"):
                menu_ui.run()
                assert menu_ui.running is False


def test_run_keyboard_interrupt(menu_ui: MenuUI) -> None:
    """Test run method handles keyboard interrupt."""
    with patch("opengov_english.ui.menu.Prompt.ask", side_effect=KeyboardInterrupt()):
        with patch.object(Console, "clear"):
            with patch.object(Console, "print"):
                menu_ui.run()
                assert menu_ui.running is False


def test_run_all_menu_options(menu_ui: MenuUI) -> None:
    """Test run method handles all menu options."""
    choices = ["1", "2", "3", "4", "5", "6", "7", "0"]
    inputs = []
    for choice in choices:
        inputs.append(choice)
        if choice != "0":
            inputs.append("")  # Empty input for each submenu
            inputs.append("")  # Press Enter to continue

    with patch("opengov_english.ui.menu.Prompt.ask", side_effect=inputs):
        with patch.object(Console, "clear"):
            with patch.object(Console, "print"):
                menu_ui.run()
                assert menu_ui.running is False


def test_run_exception_handling(menu_ui: MenuUI) -> None:
    """Test run method handles exceptions."""
    with patch(
        "opengov_english.ui.menu.Prompt.ask", side_effect=[Exception("Test error"), "", "0"]
    ):
        with patch.object(Console, "clear"):
            with patch.object(Console, "print"):
                menu_ui.run()
                assert menu_ui.running is False
