# ConnectX – Intelligent Game Agent

ConnectX is a Python implementation of two-player Connect Four on a 6 × 7 board. It provides Human vs AI and Human vs Human play through a Pygame interface. The AI uses depth-limited Minimax, alpha-beta pruning, a window-based heuristic, and center-first move ordering.

## Objectives and rules

The project demonstrates adversarial search and compares search optimizations. Players alternate dropping pieces into columns; pieces occupy the lowest open cell. The first player to connect four horizontally, vertically, or diagonally wins. A full board without a winner is a draw.

## Features and AI

- Human vs AI and Human vs Human modes; restart and menu navigation.
- Easy, Medium, and Hard use search depths 2, 4, and 5.
- Minimax alternates maximizing RED and minimizing YELLOW and evaluates from RED's perspective.
- Alpha-beta pruning skips branches that cannot change the current decision.
- The heuristic rewards center control and windows containing two or three friendly pieces, while penalizing opponent threats.
- Move ordering searches columns nearest the center first, often improving pruning without changing the minimax value.

## Architecture

`game/board.py` contains board operations, `game/rules.py` checks wins, and `game/engine.py` manages turns and terminal state. `ai/evaluation.py`, `ai/minimax.py`, and `ai/benchmark.py` implement evaluation, search, and measurement. `gui/` contains the menu, game screen, and drawing helpers; `main.py` starts the application.

```text
main.py -> gui -> game engine -> board and rules
                    AI search -> evaluation
```

## Installation and play

Use Python 3.13 or a compatible Python version. Install dependencies and launch from the project directory:

```powershell
python -m pip install -r requirements.txt
python main.py
```

Choose a mode and (for AI games) a difficulty, then click a column to play. Restart resets the current game; Menu returns to mode selection. In Human vs AI, RED is the human and YELLOW is the AI.

## Tests

```powershell
python -m pytest -v
```

Tests cover board operations, win rules, engine state, and AI decisions. They do not require GUI interaction.

## Benchmark methodology and results

The benchmark evaluates the same position at the same depth for plain Minimax, alpha-beta, and alpha-beta with center-first ordering. Times below are means of three runs at depth 4 on this machine; they are observations, not hardware-independent guarantees. Results vary by hardware, Python runtime, and board position. Node and prune counts are deterministic for these searches.

| Position | Algorithm | Mean seconds | Mean nodes | Mean pruned | Score |
|---|---|---:|---:|---:|---:|
| Empty board | Minimax | 0.120597 | 2801 | 0 | 6 |
| Empty board | Alpha-beta | 0.011856 | 419 | 450 | 6 |
| Empty board | Alpha-beta + ordering | 0.004699 | 178 | 355 | 6 |
| Opening (6 moves) | Minimax | 0.102294 | 2759 | 0 | 21 |
| Opening (6 moves) | Alpha-beta | 0.025515 | 796 | 598 | 21 |
| Opening (6 moves) | Alpha-beta + ordering | 0.005429 | 144 | 347 | 21 |

## Limitations and future work

Search depth is fixed per difficulty and the heuristic is intentionally simple; the interface performs AI search synchronously. Future work could add configurable benchmark positions, stronger tactical evaluation, and asynchronous search. No benchmark results should be assumed for other systems.
