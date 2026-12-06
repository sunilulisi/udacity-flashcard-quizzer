"""Tests for quiz orchestrator."""

import pytest
from unittest.mock import Mock

from utils.models import Card, QuizSession
from utils.quiz import QuizOrchestrator
from utils.strategies import SequentialStrategy
from utils.ui import TerminalUI


def test_quiz_orchestrator_runs_all_cards(sample_cards: list[Card]) -> None:
    """Test that orchestrator presents all cards."""
    session = QuizSession(cards=sample_cards)
    strategy = SequentialStrategy()

    # Mock UI to simulate user answers
    ui = Mock(spec=TerminalUI)
    ui.get_user_answer.return_value = "correct_answer"

    orchestrator = QuizOrchestrator(session, strategy, ui)
    orchestrator.run()

    # Should present each card once
    assert ui.present_card.call_count == len(sample_cards)
    # Should show feedback for each card
    assert ui.show_feedback.call_count == len(sample_cards)
    # Should show summary at end
    ui.show_session_summary.assert_called_once()


def test_quiz_orchestrator_records_results(sample_cards: list[Card]) -> None:
    """Test that orchestrator records quiz results."""
    session = QuizSession(cards=sample_cards)
    strategy = SequentialStrategy()

    ui = Mock(spec=TerminalUI)
    ui.get_user_answer.side_effect = ["4", "Paris", "wrong"]

    orchestrator = QuizOrchestrator(session, strategy, ui)
    orchestrator.run()

    assert len(session.results) == 3


def test_check_answer_case_insensitive() -> None:
    """Test answer checking is case-insensitive."""
    assert QuizOrchestrator._check_answer("Paris", "paris") is True
    assert QuizOrchestrator._check_answer("PARIS", "paris") is True
    assert QuizOrchestrator._check_answer("paris", "PARIS") is True
    assert QuizOrchestrator._check_answer("Paris", "London") is False


def test_check_answer_whitespace() -> None:
    """Test answer checking with whitespace."""
    # Exact match required after normalization
    assert QuizOrchestrator._check_answer("hello", "hello") is True
    assert QuizOrchestrator._check_answer(" hello ", " hello ") is True
    assert QuizOrchestrator._check_answer("hello", "hello world") is False


def test_quiz_orchestrator_accuracy_calculation(sample_cards: list[Card]) -> None:
    """Test that quiz results show correct accuracy."""
    session = QuizSession(cards=sample_cards)
    strategy = SequentialStrategy()

    ui = Mock(spec=TerminalUI)
    # Simulate: correct, wrong, correct
    ui.get_user_answer.side_effect = [
        sample_cards[0].back,  # Correct
        "wrong",  # Wrong
        sample_cards[2].back,  # Correct
    ]

    orchestrator = QuizOrchestrator(session, strategy, ui)
    orchestrator.run()

    accuracy = session.get_accuracy()
    assert accuracy == pytest.approx(66.67, rel=0.1)


def test_quiz_orchestrator_ui_feedback(sample_cards: list[Card]) -> None:
    """Test that orchestrator provides correct feedback."""
    session = QuizSession(cards=sample_cards)
    strategy = SequentialStrategy()

    ui = Mock(spec=TerminalUI)
    ui.get_user_answer.return_value = "wrong_answer"

    orchestrator = QuizOrchestrator(session, strategy, ui)
    orchestrator.run()

    # Check that show_feedback was called with correct parameters
    calls = ui.show_feedback.call_args_list
    for i, call in enumerate(calls):
        correct, user_answer, right_answer = call[0]
        assert correct is False
        assert user_answer == "wrong_answer"
        assert right_answer == sample_cards[i].back
