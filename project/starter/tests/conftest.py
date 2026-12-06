"""Pytest configuration and shared fixtures."""

import pytest

from utils.models import Card, Deck, QuizSession


@pytest.fixture
def sample_cards() -> list[Card]:
    """Sample cards for testing."""
    return [
        Card(front="What is 2+2?", back="4"),
        Card(front="What is the capital of France?", back="Paris"),
        Card(front="What is Python?", back="A programming language"),
    ]


@pytest.fixture
def sample_deck(sample_cards: list[Card]) -> Deck:
    """Sample deck for testing."""
    return Deck(name="test_deck", cards=sample_cards)


@pytest.fixture
def quiz_session(sample_cards: list[Card]) -> QuizSession:
    """Quiz session for testing."""
    return QuizSession(cards=sample_cards)
