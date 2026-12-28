import time
from equity_calculator import EquityCalculator
from range import Range

# Initialize and parse the two competing preflop hand ranges (AK vs any random hand)
range1 = Range()
range2 = Range()
range1.rangeParser("AK")
range2.rangeParser("random")

# Instantiate the Monte Carlo equity calculator for the preflop matchup
calc = EquityCalculator(range1, range2)

# Run 10,000 simulated deals and measure execution time with a high-resolution timer
iterations = 10_000
start = time.perf_counter()
eq1, eq2 = calc.calculateEquity(iterations=iterations)
elapsed = time.perf_counter() - start

# Display resulting equities, total runtime, and simulation throughput (iterations/sec)
print(f"Equity: {eq1:.4f} vs {eq2:.4f}")
print(f"Elapsed: {elapsed:.3f}s")
print(f"Throughput: {iterations / elapsed:,.0f} iterations/sec")