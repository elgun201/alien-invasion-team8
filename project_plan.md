# Project Plan — Pink Word Quest (Phase 2)

## 1. Role Division & Responsibilities
* **Role 1 — System Architect & Project Lead (`settings.py`, `alien_invasion.py`, `docs/project_plan.md`):** Maintains game loop integration, speed/difficulty scaling settings, project board setup, and milestone tracking.
* **Role 2 — Fleet & Collision Engineer (`alien.py`, `ship.py`, `bullet.py`, `game_functions.py`):** Maintains option card movement/edge checks, ship controls, collision handling, and visual animations.
* **Role 3 — UI, Scoring & Scenario Designer (`game_stats.py`, `scoreboard.py`, `button.py`, `docs/scenario_document.md`):** Maintains HUD indicators, state resets, UI buttons, and the scenario specification.
* **Role 4 — QA & Testing Engineer (`tests/test_alien_invasion.py`, `docs/chapter11_summary.md`, `README.md`):** Maintains the `unittest` suite, Chapter 11 summary, repository documentation, and code quality checks.

## 2. Resource Plan
* **Human Resources:** 3–4 team members collaborating asynchronously with scheduled check-ins leading up to **December 20, 2026**, targeting roughly 15–19 hours per member across reading/testing, gameplay/animations, scenario documentation, and final QA.
* **Technical Resources:** Python 3.10+, Pygame, Git & GitHub for version control/PRs, and a Project Board (GitHub Projects, Trello, or Notion) for task tracking.

## 3. Milestone Schedule (Deadline: December 20, 2026)

| Milestone | Target Date | Owner(s) | Deliverable |
| :--- | :--- | :--- | :--- |
| 1. Ch. 11 Summary & Unit Tests | Dec 10, 2026 | QA & Testing Engineer | `docs/chapter11_summary.md` & `tests/test_alien_invasion.py` |
| 2. Speed Scaling & Question Bank | Dec 14, 2026 | System Architect & Fleet Engineer | `settings.py`, `game_functions.py`, `alien.py`, `ship.py` |
| 3. Scenario Spec & End Animations | Dec 17, 2026 | UI/Scenario Designer & Fleet Engineer | `docs/scenario_document.md`, broken/blooming heart effects |
| 4. Final QA, Docs & Submission | Dec 19–20, 2026 | Full Team | Passing `python -m unittest`, `README.md`, `requirements.txt`, `.gitignore` |
