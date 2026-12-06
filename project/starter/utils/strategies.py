"""Quiz strategies using the Strategy Pattern."""

import random
from abc import ABC, abstractmethod

from utils.models import Card, QuizSession


class QuizStrategy(ABC):
    """Abstract base strategy for quiz modes."""

    @abstractmethod
    def get_next_card(self, session: QuizSession) -> Card | None:
        """
        Get the next card to present to the user.

        Args:
            session: Current quiz session.

        Returns:
            Next Card, or None if quiz is complete.
        """
        pass


class SequentialStrategy(QuizStrategy):
    """Present cards in order from start to end."""

    def get_next_card(self, session: QuizSession) -> Card | None:
        """Get next card in sequential order."""
        if session.current_index < len(session.cards):
            card = session.cards[session.current_index]
            session.current_index += 1
            return card
        return None


class RandomStrategy(QuizStrategy):
    """Present cards in random order."""

    def __init__(self) -> None:
        self.shuffled_cards: list[Card] = []
        self.initialized = False

    def get_next_card(self, session: QuizSession) -> Card | None:
        """Get next card in random order (shuffled once at start)."""
        if not self.initialized:
            self.shuffled_cards = session.cards.copy()
            random.shuffle(self.shuffled_cards)
            self.initialized = True

        if session.current_index < len(self.shuffled_cards):
            card = self.shuffled_cards[session.current_index]
            session.current_index += 1
            return card
        return None


class AdaptiveStrategy(QuizStrategy):
    """Prioritize cards the user got wrong."""

    def __init__(self) -> None:
        self.card_queue: list[Card] = []
        self.initialized = False

    def get_next_card(self, session: QuizSession) -> Card | None:
        """Get next card, prioritizing missed cards."""
        if not self.initialized:
            self._initialize_queue(session)
            self.initialized = True

        # If user just answered a question, check if it was wrong
        # and add it to the queue to revisit
        if session.results:
            last_result = session.results[-1]
            if not last_result.correct:
                # Add wrong card back to queue if not already there
                if last_result.card not in self.card_queue:
                    self.card_queue.append(last_result.card)

        if self.card_queue:
            return self.card_queue.pop(0)
        return None

    def _initialize_queue(self, session: QuizSession) -> None:
        """Initialize card queue with all cards in random order."""
        self.card_queue = session.cards.copy()
        random.shuffle(self.card_queue)
