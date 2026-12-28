# Monte Carlo Poker Equity Calculator

A modular, statistically validated Texas Hold'em Monte Carlo equity calculator written in pure Python. Designed with a 32-bit bitwise hand evaluator, full range parsing and blocker math, and an interactive CLI for preflop through river simulations.

## Features
* **32-Bit Bitwise Hand Evaluator (`hand_evaluator.py`)**: Scores hands and kickers via bit-shifting for fast, deterministic comparisons across all 10 hand rankings (including wheel straights A-2-3-4-5).
* **Range Parser & Blocker Math (`range.py`)**: Supports exact hands (`AKs`, `QQ`), plus/dash notation (`JJ+`, `A2s-A5s`), wildcard ranges (`random`), set operations, canonical range compression, and dead-card filtering.
* **Optimized Monte Carlo Engine (`equity_calculator.py`)**: Pre-filters board-colliding combos and reuses a pre-built `baseCards` deck outside the hot loop, using `random.sample()` for remaining community cards.
* **Statistical Validation (`test_equity_calculator.py`, `test_hand_evaluator.py`, `test_range.py`)**: `pytest` suite covering preflop (`AA` vs `KK`, `AKs` vs `QQ`), flop, turn, deterministic river boards, impossible-matchup `ValueError` checks, and equity conservation (`equity1 + equity2 = 1.0`).
* **Interactive CLI (`main.py`)**: Prompts for Hero/Villain ranges, iteration count, and street (`preflop`, `flop`, `turn`, `river`), outputting equities with a **95% confidence interval (`±1.96 SE`)**, elapsed time, and throughput.

## Performance Benchmark
10,000 iterations of `AK` vs `random` (`benchmark.py`):

| Version | Elapsed Time | Throughput |
| :--- | :--- | :--- |
| Baseline (rebuild `Deck()` + shuffle 52) | `0.747s` | `13,381 iters/sec` |
| Optimized (`baseCards` + `random.sample()`) | `0.465s` | `21,525 iters/sec` |
| **Improvement** | **-37.8%** | **1.61x faster** |

## Technologies
* Python (standard library: `random`, `time`, `math`)
* `pytest`

## Future Improvements
* Shorthand card input in the CLI (e.g., `As 7s 2c`)
* Exact enumeration for turn/river spots where remaining card combinations are small
* Expected value (EV) and pot-odds calculations on top of raw equity
