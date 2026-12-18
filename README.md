# ConnectX – Intelligent Connect Four Game Agent

ConnectX is a Python 3.13 desktop Connect Four game with Human vs AI and Human vs Human play. Its AI searches the game tree with Minimax and alpha-beta pruning, guided by a board heuristic and center-first move ordering.

## Overview

The game uses a 6-row by 7-column board. Players drop pieces into columns and win by connecting four horizontally, vertically, or diagonally. Pygame provides the menu and graphical game screen.

## Features

- Human vs AI and Human vs Human modes.
- Easy, Medium, and Hard AI search depths of 2, 4, and 5 plies.
- Restart and return-to-menu controls.
- Minimax search, alpha-beta pruning, heuristic evaluation, and center-first move ordering.
- Pytest unit tests for board operations, rules, engine behavior, and AI.

## Technologies

- Python 3.13 (the version used for the previously recorded successful test run)
- Pygame for the graphical interface
- pytest for development tests

## AI

Minimax alternates RED as maximizing and YELLOW as minimizing, and scores positions from RED's perspective. Alpha-beta pruning stops exploring branches when alpha is at least beta. The heuristic weights center control and four-cell windows: friendly fours score 100, threes with an empty cell score 5, pairs with two empty cells score 2, and opponent threes with an empty cell incur a penalty of 4. Move ordering searches columns closest to the center first.

In Human vs AI, the human plays RED and the AI plays YELLOW. The selected difficulty sets the AI search depth to 2, 4, or 5 plies respectively.

## Installation and run (Windows PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

Run tests with:

```powershell
python -m pytest -v
```

The application itself requires Pygame; pytest is listed for running the development test suite.

## Project structure

```text
ConnectX/
├── ai/                 # Evaluation, Minimax, and benchmark search
├── game/               # Board operations, rules, and game engine
├── gui/                # Pygame menu, game screen, and drawing helpers
├── tests/              # Board, rule, engine, and AI tests
├── docs/               # Architecture, algorithms, rules, benchmark, testing
├── main.py             # Application entry point and screen navigation
└── requirements.txt    # Pygame and pytest dependencies
```

See [Architecture](docs/ARCHITECTURE.md), [AI algorithms](docs/AI_ALGORITHMS.md), [Game rules](docs/GAME_RULES.md), and [Testing](docs/TESTING.md) for details.

## Benchmark summary

The documented results are previously recorded measurements at depth 4 with three repeats on an empty board and a six-move opening. They are not universal timing guarantees; hardware and execution conditions affect elapsed time. Full methodology, results, and the meaning of the pruning counter are in [Benchmark](docs/BENCHMARK.md).

## Screenshots

### Main menu

![ConnectX main menu showing Human vs AI and Human vs Human modes and the three difficulty options.](docs/images/main-menu.png)

*The main menu lets players choose a game mode and AI difficulty.*

### Gameplay

![Connect Four gameplay screen showing an empty board, RED's turn, and Menu and Restart controls.](docs/images/gameplay.png)

*The game screen displays the board and current player's turn, with controls to return to the menu or restart.*

![Connect Four gameplay screen showing RED and YELLOW pieces on the board.](docs/images/ai-gameplay.png)

*A Human vs AI game in progress, with pieces placed by both players.*

## Future improvements

Potential improvements include deeper search or stronger tactical evaluation and moving synchronous AI search off the GUI event loop. These are not current features.

## License

No license has been selected or included. All rights remain with the project author unless a license is added.
