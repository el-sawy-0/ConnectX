# Testing

The project uses pytest. Tests are deterministic unit tests and do not require opening the Pygame interface.

## Test modules

- `tests/test_board.py` checks dimensions, empty initialization, valid columns, gravity placement, full columns, and independent board copies.
- `tests/test_rules.py` checks horizontal, vertical, and both diagonal wins, plus a no-winner position.
- `tests/test_engine.py` checks initial state, turn switching, invalid moves, win and draw detection, moves after a win, and reset.
- `tests/test_ai.py` checks heuristic behavior, valid and winning moves, blocking an immediate threat, move ordering, score equivalence across search variants, and benchmark result shape.

Run from the project root in PowerShell:

```powershell
python -m pytest -v
```

Previously verified result: **27 passed, 0 failed** using Python 3.13.8 and pytest 9.2.0. This is a historical result, not a test run performed while writing this documentation.
