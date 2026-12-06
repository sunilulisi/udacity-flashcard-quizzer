"""Load flashcard decks from JSON files."""

import json
from pathlib import Path
from typing import Any

from utils.models import Card, Deck


class DeckLoader:
    """Load flashcard decks from JSON files with validation."""

    def load(self, file_path: str) -> Deck:
        """
        Load a flashcard deck from JSON.

        Supports two formats:
        1. Array: [{"front": "...", "back": "..."}, ...]
        2. Object: {"cards": [{"front": "...", "back": "..."}, ...]}

        Args:
            file_path: Path to JSON file.

        Returns:
            Deck object with loaded cards.

        Raises:
            FileNotFoundError: If file doesn't exist.
            ValueError: If JSON is invalid or malformed.
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Deck file not found: {file_path}")

        if path.suffix.lower() != ".json":
            raise ValueError(f"Expected .json file, got: {path.suffix}")

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in {file_path}: {e}")

        cards = self._parse_cards(data)
        deck_name = path.stem
        return Deck(name=deck_name, cards=cards)

    def _parse_cards(self, data: Any) -> list[Card]:
        """Parse cards from JSON data (supports two formats)."""
        if isinstance(data, list):
            return self._parse_array_format(data)
        elif isinstance(data, dict):
            return self._parse_object_format(data)
        else:
            raise ValueError(f"JSON must be array or object, got {type(data).__name__}")

    def _parse_array_format(self, data: list[Any]) -> list[Card]:
        """Parse array format: [{"front": "...", "back": "..."}, ...]"""
        cards: list[Card] = []
        for i, item in enumerate(data):
            if not isinstance(item, dict):
                raise ValueError(
                    f"Card {i}: expected object, got {type(item).__name__}"
                )
            card = self._validate_card(item, i)
            cards.append(card)
        return cards

    def _parse_object_format(self, data: dict[str, Any]) -> list[Card]:
        """Parse object format: {"cards": [{"front": "...", "back": "..."}, ...]}"""
        if "cards" not in data:
            raise ValueError('JSON object must contain "cards" key')

        cards_data = data["cards"]
        if not isinstance(cards_data, list):
            raise ValueError(
                f'"cards" must be an array, got {type(cards_data).__name__}'
            )

        cards: list[Card] = []
        for i, item in enumerate(cards_data):
            if not isinstance(item, dict):
                raise ValueError(
                    f"Card {i}: expected object, got {type(item).__name__}"
                )
            card = self._validate_card(item, i)
            cards.append(card)
        return cards

    @staticmethod
    def _validate_card(card: dict[str, Any], index: int) -> Card:
        """Validate a card has 'front' and 'back' as non-empty strings."""
        if "front" not in card:
            raise ValueError(f"Card {index}: missing 'front' field")
        if "back" not in card:
            raise ValueError(f"Card {index}: missing 'back' field")

        front = card["front"]
        back = card["back"]

        if not isinstance(front, str):
            raise ValueError(
                f"Card {index}: 'front' must be string, got {type(front).__name__}"
            )
        if not isinstance(back, str):
            raise ValueError(
                f"Card {index}: 'back' must be string, got {type(back).__name__}"
            )

        if not front.strip():
            raise ValueError(f"Card {index}: 'front' cannot be empty")
        if not back.strip():
            raise ValueError(f"Card {index}: 'back' cannot be empty")

        return Card(front=front.strip(), back=back.strip())
