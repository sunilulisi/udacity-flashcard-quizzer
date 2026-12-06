"""Quiz orchestrator that coordinates the quiz flow."""

from utils.models import QuizResult, QuizSession
from utils.strategies import QuizStrategy
from utils.ui import TerminalUI


class QuizOrchestrator:
    """Orchestrate a complete quiz session."""

    def __init__(
        self, session: QuizSession, strategy: QuizStrategy, ui: TerminalUI
    ) -> None:
        """
        Initialize the quiz orchestrator.

        Args:
            session: Quiz session with cards to quiz on.
            strategy: Quiz strategy (Sequential, Random, or Adaptive).
            ui: UI handler for displaying cards and feedback.
        """
        self.session = session
        self.strategy = strategy
        self.ui = ui

    def run(self) -> None:
        """Run the complete quiz."""
        while True:
            card = self.strategy.get_next_card(self.session)
            if card is None:
                break

            card_number = len(self.session.results) + 1
            self.ui.present_card(card, card_number, len(self.session.cards))

            user_answer = self.ui.get_user_answer()
            correct = self._check_answer(user_answer, card.back)

            self.ui.show_feedback(correct, user_answer, card.back)

            result = QuizResult(card=card, user_answer=user_answer, correct=correct)
            self.session.add_result(result)

        self.ui.show_session_summary(self.session)

    @staticmethod
    def _check_answer(user_answer: str, correct_answer: str) -> bool:
        """Check if user's answer matches the correct answer (case-insensitive)."""
        return user_answer.lower() == correct_answer.lower()
