"""Domain models for flashcard quizzing."""

from dataclasses import dataclass, field


@dataclass
class Card:
    """A single flashcard with front and back."""

    front: str
    back: str


@dataclass
class QuizResult:
    """Result of answering a single question."""

    card: Card
    user_answer: str
    correct: bool


@dataclass
class QuizSession:
    """Tracks the state of an ongoing quiz."""

    cards: list[Card]
    results: list[QuizResult] = field(default_factory=list)
    current_index: int = 0

    def add_result(self, result: QuizResult) -> None:
        """Record a quiz result."""
        self.results.append(result)

    def get_accuracy(self) -> float:
        """Calculate accuracy percentage."""
        if not self.results:
            return 0.0
        correct = sum(1 for r in self.results if r.correct)
        return (correct / len(self.results)) * 100

    def get_missed_cards(self) -> list[Card]:
        """Get cards the user got wrong."""
        return [r.card for r in self.results if not r.correct]


@dataclass
class Deck:
    """A collection of flashcards."""

    name: str
    cards: list[Card]

    def __len__(self) -> int:
        return len(self.cards)
