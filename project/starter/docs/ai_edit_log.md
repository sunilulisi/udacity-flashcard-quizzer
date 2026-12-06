# AI Edit Log

**Instructions:** Use this document to track all your interactions with AI assistants during the project. This log will help you reflect on your AI collaboration process and demonstrate your learning journey.

## How to Use This Log

For each AI interaction, create a new entry with the following structure:

### Entry Template
```
## [Date] - [Brief Description]

**Context:** What were you trying to accomplish?
**AI Tool Used:** Claude/ChatGPT/Copilot/etc.
**Prompt/Request:** What exactly did you ask the AI?
**AI Response:** Summary of what the AI generated (don't copy entire code blocks)
**Changes Made:** What modifications did you make to the AI's suggestions?
**Reasoning:** Why did you make those changes?
**Outcome:** What was the final result?
**Lessons Learned:** What did you learn from this interaction?
```

---

## Example Entry

> This entry shows the expected level of detail. It does **not** count toward your five required entries. Delete it before you submit.

### 2024-01-15 - Flashcard Loader Validation

**Context:** I needed a module that loads flashcards from a JSON file and rejects bad data with a clear message instead of a traceback.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Create `data_loader.py` with a function that loads flashcards from a JSON file. Support both a plain list of `{"front", "back"}` objects and a `{"cards": [...]}` wrapper. Raise a custom exception with a helpful message if the file is missing, the JSON is malformed, or a card has no `back`. Use type hints."

**AI Response:** Claude generated a `load_flashcards()` function and a `FlashcardLoadError` exception. It handled both JSON formats and a missing file, but it caught every exception with a bare `except:` and only checked for `front`.

**Changes Made:** 
- Replaced the bare `except:` with specific `FileNotFoundError` and `json.JSONDecodeError` handlers
- Added validation that every card has non-empty `front` and `back` strings
- Added the card's position to the error message so the user can find the bad entry

**Reasoning:** 
- A bare `except:` hides real bugs, including `KeyboardInterrupt`
- A card without a `back` would break the quiz loop later, far from the cause
- A message that names the bad card is far easier to act on

**Outcome:** The loader now rejects bad decks with one readable line, and `test_load_missing_required_field` passes.

**Lessons Learned:** 
- AI covered the happy path well but under-specified the error handling
- Naming the exact failure cases in the prompt produced better code than asking for "error handling"
- Each requirement in the prompt should map to a test

---

## Your Log Entries

### 2026-12-06 - Modular Architecture Design

**Context:** Starting the Flashcard Quizzer project, I needed to design a clean, maintainable architecture following the specification's requirements for separation of concerns and the Strategy pattern for quiz modes.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Create a modular Python CLI for flashcards. Separate JSON loading, domain models, quiz strategies, terminal UI, quiz orchestration, and CLI parsing. Provide a JSON deck and pytest configuration."

**AI Response:** Claude generated six core modules: `models.py` with dataclasses (Card, Deck, QuizSession, QuizResult), `loader.py` with comprehensive JSON validation, `strategies.py` implementing Strategy pattern with three concrete strategies, `ui.py` for terminal interaction, `quiz.py` as the orchestrator, and `main.py` as the CLI entry point using argparse.

**Changes Made:** 
- Initially the AI used TypedDict for Card, but I verified dataclasses were better (cleaner attribute access, better IDE support)
- Reviewed the Strategy pattern implementation to ensure each strategy was truly independent
- Added pytest.ini configuration for test discovery

**Reasoning:** 
- Dataclasses provide better type safety than TypedDict for this use case
- Each module should have one clear responsibility
- Strategy pattern enables adding new modes (e.g., Spaced Repetition) without changing existing code

**Outcome:** Clean architecture with six well-separated modules, each testable independently. The design passes code review for SOLID principles.

**Lessons Learned:** 
- Starting with a clear architectural sketch before writing code prevents refactoring later
- Design patterns like Strategy add initial complexity but pay off with extensibility
- Modular design makes it easy to test each component in isolation

---

### 2026-12-06 - JSON Loader with Graceful Error Handling

**Context:** The specification requires loading flashcards from two JSON formats with validation that provides helpful error messages instead of stack traces.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Build `loader.py` to load flashcards from JSON files. Support two formats: array `[{"front": "...", "back": "..."}]` and object with 'cards' key. Include validation with graceful error handling (no stack traces). Add type hints."

**AI Response:** Claude generated DeckLoader class with methods to parse both JSON formats, validate card structure (required fields, correct types, non-empty values), and raise ValueError with clear messages. It properly handles FileNotFoundError, JSONDecodeError, and validates file extensions.

**Changes Made:**
- Reviewed error messages to ensure they name the specific problem (e.g., "Card 2: missing 'front' field")
- Verified whitespace trimming was applied to all string fields
- Confirmed all validation errors are caught as ValueError, not generic Exception

**Reasoning:**
- Specific error messages help users fix their data files faster
- Trimming whitespace prevents subtle bugs where "API  " doesn't match "API"
- Consistent exception types make error handling easier in `main.py`

**Outcome:** 14 test cases pass, covering both JSON formats, missing files, malformed JSON, missing fields, empty fields, and type mismatches. 94% code coverage on loader.py.

**Lessons Learned:**
- Validation at data boundaries (file I/O) catches issues early
- Each validation step should have its own test case
- Clear error messages reduce user frustration and support burden

---

### 2026-12-06 - Quiz Strategies with the Strategy Pattern

**Context:** The specification requires three quiz modes (sequential, random, adaptive) that should be easy to extend. The adaptive mode must prioritize cards the user got wrong.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Build `strategies.py` using the Strategy pattern for quiz modes. Implement SequentialStrategy (cards 1 to N), RandomStrategy (shuffled), and AdaptiveStrategy (prioritize wrong cards). Include proper type hints and ensure each strategy is independent."

**AI Response:** Claude generated abstract QuizStrategy base class with abstract `get_next_card()` method, then three concrete implementations. AdaptiveStrategy maintains a queue, shuffles cards on first call, and re-queues cards that were answered incorrectly.

**Changes Made:**
- Reviewed AdaptiveStrategy's queue logic to ensure it doesn't double-add cards
- Added assertion checks in test to verify None is handled before accessing card attributes
- Verified each strategy handles quiz completion (returning None when no more cards)

**Reasoning:**
- Abstract base class ensures all strategies implement the same interface
- RandomStrategy uses local `shuffled_cards` list to cache the shuffle (don't re-shuffle each call)
- AdaptiveStrategy's queue approach is simpler than recursive re-shuffling

**Outcome:** 6 strategy tests pass, verifying sequential order, random distribution, adaptive revisiting, and quiz completion. 98% code coverage on strategies.py.

**Lessons Learned:**
- Strategy pattern creates clear contracts between caller and strategies
- Stateful strategies (RandomStrategy, AdaptiveStrategy) need careful initialization
- Testing probabilistic code (random shuffle) requires checking set equality, not sequence equality

---

### 2026-12-06 - Comprehensive Test Suite and Quality Checks

**Context:** The specification requires >80% test coverage, all code must pass Black, Flake8, and Mypy checks.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Write comprehensive tests for all modules: loader, models, strategies, quiz, and ui. Create conftest.py with fixtures. Aim for >80% coverage. Then run Black, Flake8, and Mypy to ensure code quality."

**AI Response:** Claude generated 46 test cases across 5 test modules plus conftest.py with shared fixtures, achieving 98% coverage. It identified and suggested fixes for Black formatting issues, Flake8 linting (unused imports, f-strings without placeholders), and Mypy type errors.

**Changes Made:**
- Removed 5 unused imports (Card from test_loader, MagicMock from test_quiz, etc.)
- Fixed empty f-strings like `f"✓ Correct!"` → `"✓ Correct!"`
- Added None checks in test_strategies.py to satisfy Mypy's strict type checking

**Reasoning:**
- Unused imports clutter the code and slow imports
- F-strings without placeholders are harder to read and slower at runtime
- Mypy None checks prevent AttributeError at runtime

**Outcome:** All 46 tests pass, 98% coverage, 0 Black issues, 0 Flake8 issues, 0 Mypy type errors. All quality checks pass.

**Lessons Learned:**
- Using mocks (unittest.mock.Mock) enables testing without user interaction
- pytest fixtures (`conftest.py`) reduce test boilerplate significantly
- Automated quality tools catch issues that code review might miss

---

### 2026-12-06 - Terminal UI and Quiz Orchestration

**Context:** Need to present cards to the user, collect answers, provide feedback, and show session statistics at the end.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Build `ui.py` with TerminalUI class for user interaction: present card front, get input, show feedback (correct/incorrect with actual answer), and display session summary with accuracy % and missed cards. Build `quiz.py` with QuizOrchestrator to coordinate the quiz flow, calling the strategy for next card, checking answers case-insensitively, recording results, and calling UI methods."

**AI Response:** Claude generated TerminalUI with static methods for each display task, ensuring no state is maintained. QuizOrchestrator takes Session, Strategy, and UI as constructor parameters, implements the quiz loop calling strategy.get_next_card(), comparing answers, adding results, and showing summary.

**Changes Made:**
- Reviewed the case-insensitive comparison to ensure it uses `.lower()` for both sides
- Verified QuizOrchestrator stops when strategy.get_next_card() returns None
- Confirmed summary shows accuracy as percentage, not fraction

**Reasoning:**
- Static methods in UI class make it easier to test each display independently
- Dependency injection in QuizOrchestrator enables easy testing with mocks
- Case-insensitive comparison matches user expectations for quiz applications

**Outcome:** 15 UI tests pass (output rendering, feedback, summary with/without missed cards). 6 quiz tests pass (orchestration, accuracy calculation, feedback correctness). 100% coverage on ui.py and quiz.py.

**Lessons Learned:**
- Using `capsys` pytest fixture to verify printed output is cleaner than capturing stdout manually
- Dependency injection enables testing without changing production code
- Stateless UI methods are easier to reason about and test 

---

## Tips for Effective AI Collaboration

### 1. Be Specific in Your Requests
- ❌ "Write a function"
- ✅ "Write a function that validates email addresses using regex, returns a boolean, and includes proper error handling"

### 2. Provide Context
- Include relevant code snippets
- Explain the larger goal
- Mention any constraints or requirements

### 3. Review and Understand
- Never copy AI code without understanding it
- Ask for explanations of complex logic
- Test the code before accepting it

### 4. Iterate and Refine
- Use follow-up questions to improve the code
- Ask for alternative implementations
- Request code reviews and suggestions

### 5. Document Your Process
- Keep detailed notes in this log
- Explain your decision-making process
- Track what works and what doesn't

## Common AI Collaboration Patterns

### Code Generation
- Initial implementation of classes/functions
- Boilerplate code creation
- Test case generation

### Code Review
- Ask AI to review your code for issues
- Request suggestions for improvements
- Get feedback on code structure

### Problem Solving
- Debugging help
- Algorithm suggestions
- Architecture advice

### Learning and Explanation
- Ask for explanations of complex concepts
- Request examples of design patterns
- Get guidance on best practices

## Reflection Questions

As you work through the project, consider these questions:

1. **What types of tasks did AI help with most effectively?**
2. **Where did you need to make the most modifications to AI suggestions?**
3. **What patterns did you notice in AI strengths and weaknesses?**
4. **How did your prompting technique improve over time?**
5. **What would you do differently in future AI collaborations?**

## Summary Statistics

At the end of your project, fill out these statistics:

- **Total AI interactions:** ___
- **Lines of AI-generated code used:** ___
- **Lines of AI-generated code modified:** ___
- **Most helpful AI interaction:** ___
- **Most challenging AI interaction:** ___
- **Biggest lesson learned:** ___

---

**Note:** This log is a required component of your final project report. Be thorough and honest in your documentation to demonstrate your learning process and AI collaboration skills.