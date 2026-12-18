# AI Algorithms

The live AI implementation is in `ai/minimax.py`; the benchmark has a separately configurable recursive search in `ai/benchmark.py`.

## Minimax and player roles

The search alternates turns. RED is the maximizing player and YELLOW is the minimizing player. Leaf scores are evaluated from RED's perspective, so RED prefers larger values and YELLOW prefers smaller ones. The GUI calls the search for YELLOW's turn with `maximizing_player=False`.

For each legal column, search copies the board, places the current search player's piece in the lowest empty row, and evaluates the resulting position recursively. It selects the move with the best score for the current role.

## Alpha-beta pruning

Alpha-beta keeps two bounds while exploring a branch:

- **Alpha** is the best score MAX can already guarantee.
- **Beta** is the best score MIN can already guarantee.

MAX raises alpha; MIN lowers beta. Once alpha is greater than or equal to beta, remaining siblings cannot change the choice and are skipped. This preserves the Minimax result while reducing explored work. The benchmark's `pruned` statistic adds the number of remaining siblings skipped at each cutoff; it is not a count of every descendant node those branches could have contained.

## Move ordering

`order_moves` sorts legal columns by distance from the center column, yielding center-first exploration. The live Minimax uses this ordering. The benchmark can disable ordering to compare variants. Good ordering tends to find useful bounds sooner and can increase pruning; it does not change the exact minimax score under identical search conditions.

## Heuristic evaluation

`evaluate_board(board, piece)` scores center-column pieces and scans every horizontal, vertical, and diagonal four-cell window. A friendly four receives 100 points, three friendly pieces plus one empty receives 5, two plus two empty receives 2, and an opponent three plus one empty incurs 4 points. Center occupancy contributes 3 points per piece. This is a static heuristic, not a probability of winning.

## Terminal states and scores

Search stops at the requested depth, when either color already has a four-in-a-row, or when there are no legal moves. In Minimax, a RED win scores 100000, a YELLOW win scores -100000, and a non-winning terminal board is evaluated heuristically. The benchmark search applies the corresponding terminal scores and evaluates non-winning leaves in the same RED-centric direction.

## Search depth

Difficulty maps to a fixed number of plies: Easy 2, Medium 4, Hard 5. Greater depth considers more future moves and usually costs more computation; it does not guarantee a stronger outcome because the heuristic is limited. Search is synchronous in the GUI, so deeper searches can pause input while they run.
