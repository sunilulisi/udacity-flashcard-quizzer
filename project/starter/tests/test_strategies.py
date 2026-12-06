"""Tests for quiz strategies."""

from utils.models import Card, QuizResult, QuizSession
from utils.strategies import AdaptiveStrategy, RandomStrategy, SequentialStrategy


def test_sequential_strategy_order(sample_cards: list[Card]) -> None:
    """Test sequential strategy presents cards in order."""
    session = QuizSession(cards=sample_cards)
    strategy = SequentialStrategy()

    card1 = strategy.get_next_card(session)
    card2 = strategy.get_next_card(session)
    card3 = strategy.get_next_card(session)
    card4 = strategy.get_next_card(session)

    assert card1 == sample_cards[0]
    assert card2 == sample_cards[1]
    assert card3 == sample_cards[2]
    assert card4 is None


def test_random_strategy_all_cards(sample_cards: list[Card]) -> None:
    """Test random strategy presents all cards (but possibly in different order)."""
    session = QuizSession(cards=sample_cards)
    strategy = RandomStrategy()

    cards_presented = []
    while True:
        card = strategy.get_next_card(session)
        if card is None:
            break
        cards_presented.append(card)

    assert len(cards_presented) == len(sample_cards)
    # Check that all cards are presented (compare by front)
    fronts_presented = {card.front for card in cards_presented}
    fronts_original = {card.front for card in sample_cards}
    assert fronts_presented == fronts_original


def test_random_strategy_different_seed() -> None:
    """Test that random strategy uses shuffling (might fail rarely due to randomness)."""
    cards = [
        Card(front="Q1", back="A1"),
        Card(front="Q2", back="A2"),
        Card(front="Q3", back="A3"),
        Card(front="Q4", back="A4"),
    ]

    # Run multiple times and check if we get different orders
    orders = []
    for _ in range(5):
        session = QuizSession(cards=cards.copy())
        strategy = RandomStrategy()

        order = []
        while True:
            card = strategy.get_next_card(session)
            if card is None:
                break
            order.append(card.front)
        orders.append(tuple(order))

    # At least some different orderings (statistically very likely with 5 runs)
    unique_orders = set(orders)
    assert len(unique_orders) > 1


def test_adaptive_strategy_initial(sample_cards: list[Card]) -> None:
    """Test adaptive strategy starts with all cards."""
    session = QuizSession(cards=sample_cards)
    strategy = AdaptiveStrategy()

    # Get first card
    card1 = strategy.get_next_card(session)
    assert card1 is not None


def test_adaptive_strategy_revisit_missed(sample_cards: list[Card]) -> None:
    """Test adaptive strategy revisits cards the user got wrong."""
    session = QuizSession(cards=sample_cards)
    strategy = AdaptiveStrategy()

    # Answer first card wrong
    card1 = strategy.get_next_card(session)
    assert card1 is not None
    result1 = QuizResult(card=card1, user_answer="wrong", correct=False)
    session.add_result(result1)

    # Answer second card correctly
    card2 = strategy.get_next_card(session)
    assert card2 is not None
    result2 = QuizResult(card=card2, user_answer=card2.back, correct=True)
    session.add_result(result2)

    # Answer third card correctly
    card3 = strategy.get_next_card(session)
    assert card3 is not None
    result3 = QuizResult(card=card3, user_answer=card3.back, correct=True)
    session.add_result(result3)

    # Next card should be the one we got wrong (card1)
    card_revisit = strategy.get_next_card(session)
    assert card_revisit == card1


def test_adaptive_strategy_completes(sample_cards: list[Card]) -> None:
    """Test adaptive strategy eventually completes the quiz."""
    session = QuizSession(cards=sample_cards)
    strategy = AdaptiveStrategy()

    max_iterations = len(sample_cards) * 2  # Allow revisits
    iterations = 0

    while iterations < max_iterations:
        card = strategy.get_next_card(session)
        if card is None:
            break

        # Mark all as correct to end quiz quickly
        result = QuizResult(card=card, user_answer=card.back, correct=True)
        session.add_result(result)
        iterations += 1

    assert iterations < max_iterations
    assert len(session.results) > 0
