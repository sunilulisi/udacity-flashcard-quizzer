"""Tests for terminal UI."""

from unittest.mock import patch

from utils.models import Card, QuizResult, QuizSession
from utils.ui import TerminalUI


def test_present_card_output(capsys) -> None:
    """Test card presentation output."""
    card = Card(front="What is 2+2?", back="4")
    TerminalUI.present_card(card, 1, 3)

    captured = capsys.readouterr()
    assert "What is 2+2?" in captured.out
    assert "Card 1 of 3" in captured.out


def test_show_feedback_correct(capsys) -> None:
    """Test feedback for correct answer."""
    TerminalUI.show_feedback(True, "4", "4")

    captured = capsys.readouterr()
    assert "✓ Correct!" in captured.out


def test_show_feedback_incorrect(capsys) -> None:
    """Test feedback for incorrect answer."""
    TerminalUI.show_feedback(False, "5", "4")

    captured = capsys.readouterr()
    assert "✗ Incorrect" in captured.out
    assert "You said:  5" in captured.out
    assert "Correct:   4" in captured.out


def test_show_session_summary_all_correct(capsys, sample_cards: list[Card]) -> None:
    """Test summary when all answers are correct."""
    session = QuizSession(cards=sample_cards)
    for card in sample_cards:
        result = QuizResult(card=card, user_answer=card.back, correct=True)
        session.add_result(result)

    TerminalUI.show_session_summary(session)

    captured = capsys.readouterr()
    assert "QUIZ COMPLETE" in captured.out
    assert "Total Questions: 3" in captured.out
    assert "Accuracy: 100.0%" in captured.out
    assert "🎉 Perfect score!" in captured.out


def test_show_session_summary_with_missed(capsys, sample_cards: list[Card]) -> None:
    """Test summary with missed cards."""
    session = QuizSession(cards=sample_cards)
    session.add_result(QuizResult(card=sample_cards[0], user_answer="4", correct=True))
    session.add_result(
        QuizResult(card=sample_cards[1], user_answer="wrong", correct=False)
    )
    session.add_result(
        QuizResult(card=sample_cards[2], user_answer="wrong", correct=False)
    )

    TerminalUI.show_session_summary(session)

    captured = capsys.readouterr()
    assert "QUIZ COMPLETE" in captured.out
    assert "Total Questions: 3" in captured.out
    assert "Missed 2 term(s):" in captured.out
    assert sample_cards[1].front in captured.out
    assert sample_cards[2].front in captured.out


def test_show_session_summary_no_results(capsys, sample_cards: list[Card]) -> None:
    """Test summary with no results."""
    session = QuizSession(cards=sample_cards)

    TerminalUI.show_session_summary(session)

    captured = capsys.readouterr()
    assert "QUIZ COMPLETE" in captured.out
    assert "Total Questions: 0" in captured.out
    assert "Accuracy: 0.0%" in captured.out


def test_show_welcome(capsys, sample_deck) -> None:
    """Test welcome message."""
    TerminalUI.show_welcome(sample_deck.name, "sequential", len(sample_deck.cards))

    captured = capsys.readouterr()
    assert "FLASHCARD QUIZZER" in captured.out
    assert "Deck: test_deck" in captured.out
    assert "Mode: sequential" in captured.out
    assert "Cards: 3" in captured.out


@patch("builtins.input", return_value="test answer")
def test_get_user_answer(mock_input) -> None:
    """Test getting user input."""
    answer = TerminalUI.get_user_answer()

    assert answer == "test answer"
    mock_input.assert_called_once()


@patch("builtins.input", return_value="  spaced  answer  ")
def test_get_user_answer_stripped(mock_input) -> None:
    """Test that user input is stripped of whitespace."""
    answer = TerminalUI.get_user_answer()

    assert answer == "spaced  answer"
