"""Tests for the DeckLoader module."""

import json
import pytest
from pathlib import Path

from utils.loader import DeckLoader
from utils.models import Deck


@pytest.fixture
def loader() -> DeckLoader:
    """DeckLoader instance."""
    return DeckLoader()


def test_load_array_format(loader: DeckLoader, tmp_path: Path) -> None:
    """Test loading array format JSON."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(
        json.dumps([{"front": "Q1", "back": "A1"}, {"front": "Q2", "back": "A2"}])
    )

    deck = loader.load(str(deck_file))

    assert isinstance(deck, Deck)
    assert len(deck.cards) == 2
    assert deck.cards[0].front == "Q1"
    assert deck.cards[0].back == "A1"


def test_load_object_format(loader: DeckLoader, tmp_path: Path) -> None:
    """Test loading object format JSON with 'cards' key."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(
        json.dumps(
            {"cards": [{"front": "Q1", "back": "A1"}, {"front": "Q2", "back": "A2"}]}
        )
    )

    deck = loader.load(str(deck_file))

    assert isinstance(deck, Deck)
    assert len(deck.cards) == 2
    assert deck.cards[0].front == "Q1"


def test_load_nonexistent_file(loader: DeckLoader) -> None:
    """Test error when file doesn't exist."""
    with pytest.raises(FileNotFoundError):
        loader.load("nonexistent.json")


def test_load_non_json_file(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when file is not JSON."""
    not_json = tmp_path / "test.txt"
    not_json.write_text("not json")

    with pytest.raises(ValueError, match="Expected .json file"):
        loader.load(str(not_json))


def test_load_malformed_json(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when JSON is malformed."""
    bad_json = tmp_path / "bad.json"
    bad_json.write_text("{invalid json")

    with pytest.raises(ValueError, match="Invalid JSON"):
        loader.load(str(bad_json))


def test_load_missing_front(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when card is missing 'front' field."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps([{"back": "A1"}]))

    with pytest.raises(ValueError, match="missing 'front' field"):
        loader.load(str(deck_file))


def test_load_missing_back(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when card is missing 'back' field."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps([{"front": "Q1"}]))

    with pytest.raises(ValueError, match="missing 'back' field"):
        loader.load(str(deck_file))


def test_load_empty_front(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when card 'front' is empty."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps([{"front": "", "back": "A1"}]))

    with pytest.raises(ValueError, match="'front' cannot be empty"):
        loader.load(str(deck_file))


def test_load_empty_back(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when card 'back' is empty."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps([{"front": "Q1", "back": ""}]))

    with pytest.raises(ValueError, match="'back' cannot be empty"):
        loader.load(str(deck_file))


def test_load_non_string_front(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when 'front' is not a string."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps([{"front": 123, "back": "A1"}]))

    with pytest.raises(ValueError, match="'front' must be string"):
        loader.load(str(deck_file))


def test_load_missing_cards_key(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when object format is missing 'cards' key."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps({"data": []}))

    with pytest.raises(ValueError, match='must contain "cards" key'):
        loader.load(str(deck_file))


def test_load_invalid_root_type(loader: DeckLoader, tmp_path: Path) -> None:
    """Test error when JSON root is neither array nor object."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps("invalid"))

    with pytest.raises(ValueError, match="JSON must be array or object"):
        loader.load(str(deck_file))


def test_load_whitespace_trimmed(loader: DeckLoader, tmp_path: Path) -> None:
    """Test that whitespace is trimmed from front and back."""
    deck_file = tmp_path / "test.json"
    deck_file.write_text(json.dumps([{"front": "  Q1  ", "back": "  A1  "}]))

    deck = loader.load(str(deck_file))

    assert deck.cards[0].front == "Q1"
    assert deck.cards[0].back == "A1"


def test_deck_name_from_filename(loader: DeckLoader, tmp_path: Path) -> None:
    """Test that deck name is derived from filename."""
    deck_file = tmp_path / "my_deck.json"
    deck_file.write_text(json.dumps([{"front": "Q1", "back": "A1"}]))

    deck = loader.load(str(deck_file))

    assert deck.name == "my_deck"
