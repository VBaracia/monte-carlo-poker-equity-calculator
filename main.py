from card import Card
from community_cards import CommunityCards
from equity_calculator import EquityCalculator
from range import Range
import time
import math


def main():
    # Gather Hero/Villain ranges, Monte Carlo sample size, and target street from user input
    heroRange = input("Please input the Hero's range: ")
    villainRange = input("Please input the Villain's range: ")
    iterations = int(input("How many times do you want it tested? "))
    street = input(
        "How would you like the board to look (preflop, flop, turn, river): "
    ).strip().lower()

    # Map each street name to its required number of community cards
    BOARD = {
        "preflop": 0,
        "flop": 3,
        "turn": 4,
        "river": 5,
    }

    # Fail fast if the user enters an unrecognized street
    if street not in BOARD:
        raise ValueError(
            f"Invalid street '{street}'. Choose from: preflop, flop, turn, river."
        )

    # Parse both players' range strings into internal combo sets
    range1 = Range()
    range2 = Range()
    range1.rangeParser(heroRange)
    range2.rangeParser(villainRange)

    # Initialize the equity calculator, collecting board cards only for postflop streets
    numCards = BOARD[street]
    if numCards == 0:
        equityCalculator = EquityCalculator(range1, range2)
    else:
        communityCards = CommunityCards()
        for i in range(1, numCards + 1):
            rank = input(f"Input card {i}'s rank: ")
            suit = input(f"Input card {i}'s suit: ")
            communityCards.communityCards.append(Card(suit, rank))
        equityCalculator = EquityCalculator(range1, range2, communityCards)

    # Execute the Monte Carlo simulation and time it with a high-resolution clock
    start = time.perf_counter()
    equity1, equity2 = equityCalculator.calculateEquity(iterations)
    elapsed = time.perf_counter() - start

    # Compute the 95% confidence interval margin (±1.96 * SE) and convert proportions to percentages
    standardError = math.sqrt((equity1 * equity2) / iterations) * 1.96 * 100
    equity1 *= 100
    equity2 *= 100

    # Display resulting equities with margin of error, elapsed time, and simulation throughput
    print(
        f"Hero has a {equity1:.2f}% +- {standardError:.2f}% chance of winning. "
        f"Villain has a {equity2:.2f}% +- {standardError:.2f}% chance of winning."
    )
    print(f"Elapsed: {elapsed:.3f}s")
    print(f"Throughput: {iterations / elapsed:,.0f} iterations/sec")

# Ensure interactive prompts only run when this script is executed directly
if __name__ == "__main__":
    main()