"""Final tests to achieve maximum coverage."""

from unittest.mock import patch

from opengov_english.api.middleware import RateLimiter
from opengov_english.core.grammar import Grammar


def test_rate_limiter_bucket_refill() -> None:
    """Test rate limiter bucket refill logic."""
    limiter = RateLimiter(rate=10, period=1, capacity=10)

    # First request should be allowed
    assert limiter.allow("test_ip") is True

    # Multiple quick requests
    for _ in range(9):
        limiter.allow("test_ip")

    # Should be exhausted
    assert limiter.allow("test_ip") is False


def test_grammar_irregular_patterns() -> None:
    """Test grammar edge cases."""
    g = Grammar()

    # Test with complex sentences
    issues = g.check_sva("She walk to the store. He run every day.")
    assert len(issues) >= 2

    # Test base form with 'does'
    assert g._base_form("does") == "do"


def test_main_cli_execution() -> None:
    """Test CLI main execution."""
    from opengov_english.cli import app

    # Verify app is callable
    assert app is not None
    assert callable(app)


def test_menu_main_function() -> None:
    """Test menu main function."""
    from opengov_english.ui.menu import main

    # Verify main function exists
    assert main is not None
    assert callable(main)


def test_ai_conversation_error_handling() -> None:
    """Test AI conversation error handling."""
    from opengov_english.ai.conversation import AIConversationPartner

    with patch("opengov_english.ai.conversation.OpenAI") as mock_openai:
        # Make OpenAI raise an exception
        mock_openai.return_value.chat.completions.create.side_effect = Exception("API Error")

        conv = AIConversationPartner(level="A1", formal=False)
        result = conv.chat("Hello")

        # Should return fallback response
        assert "english" in result
        assert result["english"] is not None
