# Architecture

ConnectX separates the graphical presentation, game state and rules, and computer-player search. The layers communicate through ordinary Python functions and the `GameEngine`; there is no network service or persistence layer.

## Layers

### Presentation

- `gui/menu.py` creates the mode and difficulty menu and returns a selection to `main.py`.
- `gui/game_screen.py` renders the active game, translates mouse actions into column choices, calls the engine, and invokes the AI on its turn.
- `gui/components.py` contains shared window constants and drawing helpers.
- `main.py` loops between menu and game screens and shuts down Pygame when play ends.

### Game logic

- `game/board.py` defines the 6×7 board, piece constants, valid-column checks, placement, and copying.
- `game/rules.py` detects horizontal, vertical, and both diagonal four-in-a-row patterns.
- `game/engine.py` owns the live board, current player, winner, terminal state, valid moves, and reset behavior.

### AI

- `ai/evaluation.py` scores four-cell windows and center-column occupancy.
- `ai/minimax.py` searches alternating RED-max / YELLOW-min moves using alpha-beta bounds and center-first ordering.
- `ai/benchmark.py` exposes a configurable search used to compare plain Minimax, alpha-beta, and alpha-beta with move ordering, tracking elapsed time, nodes, and skipped moves.

## Communication and execution flow

1. `main.py` creates `MainMenu` and receives a mode and difficulty.
2. `GameScreen` creates a `GameEngine` and draws the engine board through shared components.
3. A valid human click is passed to `GameEngine.make_move`, which places the piece, checks for a win or draw, and otherwise changes the player.
4. In Human vs AI, when YELLOW is current, the screen passes a board copy to `minimax`; the selected column is applied through the same engine method.
5. Restart calls `GameEngine.reset`. Menu navigation returns to the outer loop; quit returns to `main.py` for Pygame shutdown.

## Separation of concerns

The GUI does not implement win detection or board placement rules; it requests moves from the engine. Search operates on copied boards rather than changing the displayed board. The engine is independent of Pygame, which lets its state transitions be tested without GUI interaction.
