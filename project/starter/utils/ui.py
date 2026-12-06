"""Terminal UI for flashcard quizzing."""

from utils.models import Card, QuizSession


class TerminalUI:
    """Handle user interaction and display in the terminal."""

    @staticmethod
    def present_card(card: Card, card_number: int, total_cards: int) -> None:
        """Display a flashcard's front side."""
        print(f"\n{'='*60}")
        print(f"Card {card_number} of {total_cards}")
        print(f"{'='*60}")
        print(f"\n{card.front}\n")

    @staticmethod
    def get_user_answer() -> str:
        """Prompt user for their answer."""
        return input("Your answer: ").strip()

    @staticmethod
    def show_feedback(correct: bool, user_answer: str, correct_answer: str) -> None:
        """Display feedback on the user's answer."""
        if correct:
            print("✓ Correct!")
        else:
            print("✗ Incorrect.")
            print(f"  You said:  {user_answer}")
            print(f"  Correct:   {correct_answer}")

    @staticmethod
    def show_session_summary(session: QuizSession) -> None:
        """Display end-of-quiz statistics."""
        total = len(session.results)
        accuracy = session.get_accuracy()
        missed = session.get_missed_cards()

        print(f"\n{'='*60}")
        print("QUIZ COMPLETE")
        print(f"{'='*60}")

        print(f"\nTotal Questions: {total}")
        print(f"Accuracy: {accuracy:.1f}%")

        if missed:
            print(f"\nMissed {len(missed)} term(s):")
            for card in missed:
                print(f"  • {card.front} → {card.back}")
        else:
            print("\n🎉 Perfect score!")

        print(f"\n{'='*60}\n")

    @staticmethod
    def show_welcome(deck_name: str, mode: str, total_cards: int) -> None:
        """Display welcome message."""
        print(f"\n{'='*60}")
        print("FLASHCARD QUIZZER")
        print(f"{'='*60}")
        print(f"Deck: {deck_name}")
        print(f"Mode: {mode}")
        print(f"Cards: {total_cards}")
        print(f"{'='*60}\n")
