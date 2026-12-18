# Benchmark Methodology and Previously Recorded Results

`ai/benchmark.py` compares three configurations: plain Minimax, alpha-beta, and alpha-beta with center-first move ordering. Each configuration searches the supplied board at the supplied depth, with RED maximizing and the heuristic score oriented from RED's perspective. The previously documented measurements used two identical positions for all configurations, depth 4, and three repetitions: an empty board and a legal six-move opening.

Elapsed time is the arithmetic mean of the repeated `time.perf_counter()` measurements. Node and prune counts are reported as integer means; in these recorded runs each repeat produced the same counts. The benchmark checks that each algorithm's score is consistent across its repeats. The table below contains previously recorded values; it was not newly measured for this documentation update.

| Position | Algorithm | Mean seconds | Nodes | Pruned | Score |
|---|---|---:|---:|---:|---:|
| Empty Board | Minimax | 0.129048 | 2801 | 0 | 6 |
| Empty Board | Alpha-Beta | 0.011644 | 419 | 450 | 6 |
| Empty Board | Alpha-Beta + Ordering | 0.006623 | 178 | 355 | 6 |
| Opening (6 moves) | Minimax | 0.121560 | 2759 | 0 | 21 |
| Opening (6 moves) | Alpha-Beta | 0.029067 | 796 | 598 | 21 |
| Opening (6 moves) | Alpha-Beta + Ordering | 0.002969 | 144 | 347 | 21 |

The scores match across configurations for each position, as expected with equivalent depth and evaluation. `nodes` counts recursive search calls. `pruned` counts skipped remaining moves at cutoffs in the benchmark implementation; it does not count all hypothetical descendant nodes beneath those skipped moves. Search order affects node/prune counts.

Timing depends on hardware, Python version, operating-system scheduling, and other execution conditions. These values describe only the previously recorded run and should not be treated as universal performance guarantees.
