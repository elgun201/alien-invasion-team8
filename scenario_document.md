# Pink Word Quest — Scenario Design Document

## I. Scenario Description

### 1. Goal (Objective)
The player pilots the pink cat spaceship across **4 progressive English language waves (Levels 1–4)** to clear all questions before losing all 3 heart lives or running out of time on any round:
* **Level 1 (A2 Definitions):** 2 random A2 vocabulary definition questions (15s per round).
* **Level 2 (B1 Definitions):** 2 random B1 vocabulary definition questions (14s per round).
* **Level 3 (C1 Questions):** 2 random C1 vocabulary/usage questions (13s per round).
* **Level 4 (Fill in the Blanks):** 3 random sentence completion questions (12s per round).

Completing all 4 levels awards level bonuses, triggers the blooming heart victory celebration, and records the player's high score.

### 2. Rules (Mechanics)
* **Random Question Selection (`game_functions.py`):** Each level draws `count` unique questions from `QUESTION_BANK` using `random.sample()`, and `spawn_options()` shuffles the 3 answer cards horizontally across the top of the screen.
* **Movement & Collision (`ship.py`, `alien.py`, `game_functions.py`):** The player moves left/right (`Left`/`Right` arrow keys) while the ship drifts upward toward the moving answer cards. Colliding with the correct card awards `alien_points` and advances to the next question or level.
* **Penalties & Game Over (`game_stats.py`, `game_functions.py`):** Colliding with an incorrect card or letting `time_left` reach `0` costs 1 life (`ships_left -= 1`). When `ships_left` reaches `0`, the game ends with an explosion and a split broken-heart animation.

### 3. Decision Points
* **Path vs. Timing:** Because the ship steadily drifts upward while answer cards oscillate horizontally, players must decide whether to align early for a safe hit or wait for a card's sweep while watching the countdown timer.
* **Speed vs. Accuracy:** As speeds increase across levels, rushing toward a card without reading the prompt or grammar clue risks losing a life, whereas hesitating too long risks timing out.

### 4. Difficulty Scaling
* **Faster Movement & Tighter Timers (`settings.py`, `game_functions.py`):** Advancing levels calls `increase_speed()`, increasing `alien_speed_factor`, `bullet_speed`, `ship_upward_speed`, and `ship_horizontal_speed`, while level time limits tighten from `15s` down to `12s` and point values scale up (`score_scale = 1.5`).
* **Escalating Linguistic Complexity:** Question difficulty progresses from A2 definitions to B1 definitions, C1 word precision/usage, and multi-rule fill-in-the-blank sentences.

---

## II. Player Guide & Instructions

### Controls
* **Move Left / Right:** `Left Arrow` / `Right Arrow`
* **Quit Game:** `Q` or close the window
* **Start / Restart:** Click the **START** or **Restart** button on the card

### How to Play in 60 Seconds
1. Click **START** to begin Level 1.
2. Read the definition or sentence prompt shown in the **white bar at the bottom** of the screen.
3. Watch the **timer** and remaining **hearts** in the top bar.
4. Steer the pink cat ship upward into the **floating card** that matches the correct answer.
5. Clear all questions in all 4 levels to win—or don't lose all 3 hearts!

### Scoring & Rewards
* **Correct Answer:** Earns `alien_points` (increases each level).
* **Level Completion:** Earns a level reward badge/medal plus a level bonus (`level * 100` points).
* **Best Score:** Automatically tracked in `Scoreboard` (`Best`) during the session.

---

## III. Cognitive Justification (Bloom's Taxonomy)

* **Analyze:** Players examine the prompt at the bottom (identifying whether it asks for a definition, word usage, or grammatical form/tense) alongside the moving options at the top and the remaining time before committing to a trajectory.
* **Evaluate:** When options move quickly or time runs low, players weigh the risk of a wrong collision (losing a heart and resetting ship position) against waiting for a better alignment or risking a timeout.
* **Create:** Across escalating waves with higher speeds and shorter timers, players adapt their positioning rhythm—anticipating card rebounds and timing upward movement to chain streak points through Level 4.
