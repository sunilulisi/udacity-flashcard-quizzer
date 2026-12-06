# Flashcard Quizzer

A command-line flashcard application that helps you memorize terms and definitions through interactive quizzing. Perfect for learning acronyms, vocabulary, programming concepts, or any other term-definition pairs.

## Features

### 📚 Multiple Quiz Modes

- **Sequential Mode**: Review cards in order (front to back)
- **Random Mode**: Shuffle the deck for variety in each session
- **Adaptive Mode**: Intelligently prioritize cards you've missed, helping you focus on weak areas

### 📋 Flexible Data Format

The application supports two JSON formats for maximum flexibility:

**Array Format:**
```json
[
  {"front": "API", "back": "Application Programming Interface"},
  {"front": "CDN", "back": "Content Delivery Network"}
]
```

**Object Format:**
```json
{
  "cards": [
    {"front": "def", "back": "Keyword that defines a function"},
    {"front": "len", "back": "Built-in function for string/list length"}
  ]
}
```

### ✨ Smart Quiz Features

- **Case-Insensitive Answers**: "Paris", "PARIS", "paris" all correct
- **Instant Feedback**: Immediately see if you're right or wrong
- **Session Statistics**: Track accuracy percentage and identify missed terms
- **Graceful Error Handling**: Clear, helpful error messages (never a stack trace)

## Installation

### Quick Start (Provided Workspace)

```bash
cd /voc/work/project/starter
python -m pip install -r requirements.txt
```

### On Your Own Computer

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
python -m pip install -r requirements.txt
```

## Usage

### Basic Commands

```bash
# View help
python main.py --help

# Sequential mode (default)
python main.py -f data/glossary.json

# Random mode
python main.py -m random -f data/glossary.json

# Adaptive mode (recommended for learning)
python main.py -m adaptive -f data/python_basics.json

# Full syntax
python main.py --mode sequential --file data/glossary.json
```

### Sample Walkthrough

```bash
$ python main.py -f data/glossary.json -m sequential

============================================================
FLASHCARD QUIZZER
============================================================
Deck: glossary
Mode: sequential
Cards: 10
============================================================

============================================================
Card 1 of 10
============================================================

API

Your answer: Application Programming Interface
✓ Correct!

============================================================
Card 2 of 10
============================================================

CDN

Your answer: Content Delivery Network
✓ Correct!

[... quiz continues ...]

============================================================
QUIZ COMPLETE
============================================================

Total Questions: 10
Accuracy: 80.0%

Missed 2 term(s):
  • TLS → Transport Layer Security
  • VPN → Virtual Private Network

============================================================
```

## Project Structure

```
starter/
├── main.py                      # CLI entry point with argparse
├── utils/
│   ├── __init__.py             # Package initialization
│   ├── models.py               # Domain models (Card, Deck, QuizSession)
│   ├── loader.py               # JSON loading and validation
│   ├── strategies.py           # Quiz mode strategies (Strategy pattern)
│   ├── ui.py                   # Terminal user interface
│   └── quiz.py                 # Quiz orchestration
├── tests/
│   ├── __init__.py
│   ├── conftest.py            # Pytest fixtures
│   ├── test_loader.py         # JSON loading tests
│   ├── test_models.py         # Domain model tests
│   ├── test_strategies.py     # Strategy tests
│   ├── test_quiz.py           # Quiz orchestration tests
│   └── test_ui.py             # UI output tests
├── data/
│   ├── glossary.json          # Server acronyms (array format)
│   └── python_basics.json     # Python concepts (object format)
├── docs/
│   ├── ai_edit_log.md         # AI collaboration log
│   ├── report_template.md     # Project report
│   └── design_patterns.md     # Pattern reference
├── ai_guidance/               # Prompting and review guides
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Adding Your Own Flashcard Deck

1. Create a JSON file in the `data/` directory
2. Use either format (array or object with 'cards' key)
3. Ensure each card has 'front' and 'back' fields with non-empty strings

**Example: data/spanish_vocab.json**
```json
[
  {"front": "Hola", "back": "Hello"},
  {"front": "Gracias", "back": "Thank you"},
  {"front": "Por favor", "back": "Please"}
]
```

Then run:
```bash
python main.py -f data/spanish_vocab.json -m adaptive
```

## Testing

Run the full test suite with coverage reporting:

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage report
python -m pytest tests/ --cov=utils --cov-report=html

# View coverage in browser
# Open htmlcov/index.html
```

**Current Test Status:**
- ✅ 46 tests passing
- ✅ 98% code coverage
- ✅ All edge cases tested

## Code Quality

The project follows Python best practices and passes all quality checks:

```bash
# Format code with Black
python -m black .

# Check formatting
python -m black --check .

# Lint with Flake8
python -m flake8 .

# Type check with Mypy
python -m mypy .

# Run all checks (should all pass)
python -m pytest --cov=utils
python -m black --check .
python -m flake8 .
python -m mypy .
```

**Quality Metrics:**
- 100% type hint coverage
- 98% code coverage (206/207 statements)
- 0 Black formatting issues
- 0 Flake8 linting issues
- 0 Mypy type errors

## Architecture

### Design Patterns

**Strategy Pattern** (`utils/strategies.py`):
- Base `QuizStrategy` class defines the interface
- Concrete implementations: `SequentialStrategy`, `RandomStrategy`, `AdaptiveStrategy`
- Allows easy addition of new quiz modes without modifying existing code

**Dependency Injection** (`utils/quiz.py`):
- `QuizOrchestrator` accepts Strategy, UI, and Session as constructor parameters
- Enables loose coupling and easy testing with mocks

**Domain-Driven Design** (`utils/models.py`):
- Clear separation of data models from business logic
- Dataclasses for clean, immutable domain objects

### Module Responsibilities

| Module | Responsibility | Tests |
|--------|-----------------|-------|
| `models.py` | Domain objects (Card, Deck, QuizSession) | 10 |
| `loader.py` | JSON parsing and validation | 14 |
| `strategies.py` | Quiz mode algorithms | 6 |
| `ui.py` | Terminal display and input | 10 |
| `quiz.py` | Quiz orchestration | 6 |

## Learning Outcomes

This project demonstrates:

✅ **Modular Architecture**: Clean separation of concerns enables independent testing and maintenance

✅ **Design Patterns**: Strategy pattern provides extensibility without modification

✅ **Type Safety**: Comprehensive type hints caught bugs at analysis time

✅ **Testing Best Practices**: 98% coverage, edge case testing, mocking techniques

✅ **Code Quality Tools**: Black, Flake8, Mypy integration into development workflow

✅ **AI Collaboration**: Effective prompting, code review, and refinement of AI-generated code

## Future Enhancements

Potential improvements for future versions:

- **Spaced Repetition Algorithm**: SRS-based scheduling of card review
- **Progress Persistence**: Save quiz results to track long-term improvement
- **Multiple Decks**: Quiz across merged decks
- **Analytics**: Per-card accuracy statistics and trends
- **UI Enhancements**: Progress bar, colors, keyboard shortcuts
- **Custom Scoring**: Partial credit, weighted scoring, difficulty ratings

## Troubleshooting

### File not found error
```
Error: Deck file not found: data/my_deck.json
```
Ensure the JSON file exists and the path is correct relative to where you run `python main.py`.

### Invalid JSON error
```
Error: Invalid JSON in data/glossary.json: ...
```
Check that your JSON file is valid using `python -m json.tool data/glossary.json`.

### Missing fields error
```
Error: Card 2: missing 'back' field
```
Every card must have both 'front' and 'back' fields with non-empty string values.

## Project Statistics

- **Production Code**: 207 lines (6 modules)
- **Test Code**: ~600 lines (5 test modules, 46 tests)
- **Test Coverage**: 98% (206/207 statements)
- **Quality Checks**: All passing ✅
- **Design Patterns**: 2 (Strategy, Dependency Injection)
- **Documentation**: AI log + comprehensive report

## Development

This project was developed using AI-assisted development practices:

1. **Architecture Design** with Claude AI
2. **Code Generation** with comprehensive prompting
3. **Test-Driven Validation** with 46 test cases
4. **Quality Automation** with Black, Flake8, Mypy
5. **Detailed Documentation** of AI interactions and design decisions

See `docs/ai_edit_log.md` for detailed interaction logs and `docs/report_template.md` for the comprehensive project report.

## License

[License](../../LICENSE.txt)

---

**Happy learning!** 🎓 Use Flashcard Quizzer to quickly master any set of terms and definitions.
