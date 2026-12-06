"""Tests for domain models."""

import pytest

from utils.models import Card, Deck, QuizResult, QuizSession


def test_card_creation() -> None:
    """Test Card creation."""
    card = Card(front="Q1", back="A1")
    assert card.front == "Q1"
    assert card.back == "A1"


def test_quiz_result_creation() -> None:
    """Test QuizResult creation."""
    card = Card(front="Q1", back="A1")
    result = QuizResult(card=card, user_answer="A1", correct=True)

    assert result.card == card
    assert result.user_answer == "A1"
    assert result.correct is True


def test_quiz_session_creation(sample_cards: list[Card]) -> None:
    """Test QuizSession creation."""
    session = QuizSession(cards=sample_cards)

    assert len(session.cards) == 3
    assert session.results == []
    assert session.current_index == 0


def test_quiz_session_add_result(
    quiz_session: QuizSession, sample_cards: list[Card]
) -> None:
    """Test adding results to a quiz session."""
    result = QuizResult(card=sample_cards[0], user_answer="4", correct=True)
    quiz_session.add_result(result)

    assert len(quiz_session.results) == 1
    assert quiz_session.results[0] == result


def test_quiz_session_accuracy_all_correct(
    quiz_session: QuizSession, sample_cards: list[Card]
) -> None:
    """Test accuracy calculation when all answers are correct."""
    for card in sample_cards:
        result = QuizResult(card=card, user_answer=card.back, correct=True)
        quiz_session.add_result(result)

    accuracy = quiz_session.get_accuracy()
    assert accuracy == 100.0


def test_quiz_session_accuracy_all_wrong(
    quiz_session: QuizSession, sample_cards: list[Card]
) -> None:
    """Test accuracy calculation when all answers are wrong."""
    for card in sample_cards:
        result = QuizResult(card=card, user_answer="wrong", correct=False)
        quiz_session.add_result(result)

    accuracy = quiz_session.get_accuracy()
    assert accuracy == 0.0


def test_quiz_session_accuracy_partial(
    quiz_session: QuizSession, sample_cards: list[Card]
) -> None:
    """Test accuracy calculation with mixed results."""
    quiz_session.add_result(
        QuizResult(card=sample_cards[0], user_answer="4", correct=True)
    )
    quiz_session.add_result(
        QuizResult(card=sample_cards[1], user_answer="wrong", correct=False)
    )
    quiz_session.add_result(
        QuizResult(card=sample_cards[2], user_answer="correct", correct=True)
    )

    accuracy = quiz_session.get_accuracy()
    assert accuracy == pytest.approx(66.67, rel=0.1)


def test_quiz_session_accuracy_no_results(quiz_session: QuizSession) -> None:
    """Test accuracy is 0 when no results yet."""
    accuracy = quiz_session.get_accuracy()
    assert accuracy == 0.0


def test_quiz_session_missed_cards(
    quiz_session: QuizSession, sample_cards: list[Card]
) -> None:
    """Test getting list of missed cards."""
    quiz_session.add_result(
        QuizResult(card=sample_cards[0], user_answer="4", correct=True)
    )
    quiz_session.add_result(
        QuizResult(card=sample_cards[1], user_answer="wrong", correct=False)
    )
    quiz_session.add_result(
        QuizResult(card=sample_cards[2], user_answer="wrong", correct=False)
    )

    missed = quiz_session.get_missed_cards()

    assert len(missed) == 2
    assert sample_cards[1] in missed
    assert sample_cards[2] in missed


def test_quiz_session_missed_cards_none(
    quiz_session: QuizSession, sample_cards: list[Card]
) -> None:
    """Test missed cards list when all correct."""
    for card in sample_cards:
        quiz_session.add_result(
            QuizResult(card=card, user_answer=card.back, correct=True)
        )

    missed = quiz_session.get_missed_cards()

    assert missed == []


def test_deck_creation(sample_cards: list[Card]) -> None:
    """Test Deck creation."""
    deck = Deck(name="test", cards=sample_cards)

    assert deck.name == "test"
    assert len(deck) == 3
    assert deck.cards == sample_cards
