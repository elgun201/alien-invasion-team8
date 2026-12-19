# Chapter 11 Summary: Testing Your Code

## 1. Purpose of Automated Testing
Automated testing allows developers to verify functions, classes, and game rules quickly and repeatably without manually playing through every scenario after each code edit. In a growing codebase like **Pink Word Quest**, unit tests catch regressions early when new levels, speed curves, or scenario mechanics are introduced, giving the team confidence when refactoring or merging pull requests.

## 2. Key Terminology
* **Unit Test:** A focused test that verifies a single small behavior, method, or rule in isolation.
* **Test Case:** A collection of unit tests grouped together to check related functionality of a function, class, or module.
* **Full Coverage:** Testing all relevant paths, edge cases, and behaviors of the code so no critical logic is left unverified.
* **`unittest.TestCase`:** Python's built-in base class for creating test cases whose methods starting with `test_` are automatically discovered and executed by `unittest`.
* **Common Assert Methods:**
  * `assertEqual(a, b)` / `assertNotEqual(a, b)`: Checks whether two values are equal or not equal.
  * `assertTrue(x)` / `assertFalse(x)`: Checks whether a boolean condition evaluates to `True` or `False`.
  * `assertIn(item, container)` / `assertNotIn(item, container)`: Checks membership inside a collection such as a list or dictionary.
* **`setUp()`:** A special method run before every test method in a `TestCase` to create fresh shared objects and avoid duplicated setup code.

## 3. Textbook Examples & Test-Driven Fixes
* **Testing Functions (`get_formatted_name`):** Tests are written to check standard inputs (such as first and last names) and edge cases (such as optional middle names). When a test fails because an assumption or edge case is unhandled, the test output pinpoints the mismatch so the function can be updated and re-tested.
* **Testing Classes (`AnonymousSurvey`):** `setUp()` creates a survey instance and sample responses before each test runs, and assertion methods verify that responses are stored and counted accurately. Failing tests reveal state or logic bugs in class methods before changes are considered complete.

## 4. Project Application Plan (`Pink Word Quest`)
* **`Settings` (`settings.py`):** Verify `initialize_dynamic_settings()` and `increase_speed()` scale movement speeds and point values accurately across levels.
* **`GameStats` (`game_stats.py`):** Verify `reset_stats()` restores lives (`ships_left`), score, level, and task counters cleanly for a new run.
* **`Alien` (`alien.py`):** Verify `check_edges()` detects left and right screen boundaries and returns `False` inside bounds.
* **CEFR Question Bank & Level Progression (`game_functions.py`):** Verify `QUESTION_BANK` contains at least 12 questions per category (`A2`, `B1`, `C1`, `FILL_BLANKS`), `prepare_level_tasks()` samples the expected count per level, and wrong choices or expired timers decrement lives properly.
