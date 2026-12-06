"""Flashcard Quizzer CLI application."""

import argparse
import sys

from utils.loader import DeckLoader
from utils.models import QuizSession
from utils.quiz import QuizOrchestrator
from utils.strategies import AdaptiveStrategy, RandomStrategy, SequentialStrategy
from utils.ui import TerminalUI


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        prog="Flashcard Quizzer",
        description="Load flashcards from JSON and quiz yourself in multiple modes.",
    )

    parser.add_argument(
        "-f",
        "--file",
        required=True,
        help="Path to JSON flashcard deck",
    )

    parser.add_argument(
        "-m",
        "--mode",
        choices=["sequential", "random", "adaptive"],
        default="sequential",
        help="Quiz mode (default: sequential)",
    )

    return parser.parse_args()


def get_strategy(mode: str) -> type:
    """Map mode string to strategy class."""
    strategies = {
        "sequential": SequentialStrategy,
        "random": RandomStrategy,
        "adaptive": AdaptiveStrategy,
    }
    return strategies[mode]


def main() -> None:
    """Main entry point for the CLI application."""
    args = parse_arguments()

    try:
        # Load the deck
        loader = DeckLoader()
        deck = loader.load(args.file)

        if not deck.cards:
            print("Error: Deck has no cards.", file=sys.stderr)
            sys.exit(1)

        # Create quiz session
        session = QuizSession(cards=deck.cards)

        # Select strategy based on mode
        strategy_class = get_strategy(args.mode)
        strategy = strategy_class()

        # Show welcome and run quiz
        ui = TerminalUI()
        ui.show_welcome(deck.name, args.mode, len(deck.cards))

        orchestrator = QuizOrchestrator(session, strategy, ui)
        orchestrator.run()

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
