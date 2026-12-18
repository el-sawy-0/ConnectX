# Game Rules and State

## Board and pieces

The board has 6 rows and 7 columns. In `game/board.py`, `EMPTY` is `0`, `RED` is `1`, and `YELLOW` is `2`. RED begins each new game.

## Moves and gravity

A move selects a column from 0 through 6. The column is valid while its top cell is empty. A piece is placed in the lowest empty cell in that column. Out-of-range and full columns are rejected by the engine.

## Winning and draw conditions

`game/rules.py` checks for four consecutive pieces horizontally, vertically, and along both diagonal directions. After each accepted move, the engine checks for a win. If there is no win and every top cell is occupied, the game is a draw.

## State transitions

The engine begins with an empty board, RED current, no winner, and `game_over` false. A rejected move does not change the turn. An accepted non-terminal move switches the current player. A winning move sets the winner and ends the game; a final non-winning move that fills the board ends it as a draw. Moves after game over are rejected. Reset creates a new empty board and restores the initial RED turn and non-terminal state.
