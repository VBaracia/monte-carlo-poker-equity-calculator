from community_cards import CommunityCards
from deck import Deck
from hand import Hand
from hand_evaluator import HandEvaluator
from range import Range
import random

class EquityCalculator:
    # Initializes an equity calculator object
    def __init__(self, range1, range2, communityCards=None):
        self.range1 = range1
        self.range2 = range2
        self.communityCards = communityCards


    """Performs Monte Carlo simulations to compute equity for two hand ranges.

    Simulates N iterations of dealing non-overlapping hole card combinations from
    range1 and range2, accounting for dead cards, completing any remaining
    community cards, and evaluating final hand rankings to calculate equity scores.

    Args:
        iterations (int, optional): Number of simulation runs to execute. Defaults to 10000.

    Returns:
        tuple[float, float]: Equity values (0.0 to 1.0) for range1 and range2,
        including split-pot (tie) shares.
    """
    def calculateEquity(self, iterations=10000):
        wins1 = 0
        wins2 = 0
        ties = 0
        # Convert set to list once to allow fast O(1) random choice indexing
        combos1 = list(self.range1.combos)
        combos2 = list(self.range2.combos)
        if self.communityCards is not None:
            boardCards = set(self.communityCards.communityCards)
        else:
            boardCards = set()
        # Pre-filter combos colliding with the preset board to avoid redundant checks inside the loop
        newCombos1 = []
        newCombos2 = []
        for combo in combos1:
            if combo[0] in boardCards or combo[1] in boardCards:
                continue
            else:
                newCombos1.append(combo)
        for combo in combos2:
            if combo[0] in boardCards or combo[1] in boardCards:
                continue
            else:
                newCombos2.append(combo)
        # Fail fast if the board blocks every combo in either range
        if len(newCombos1) == 0 or len(newCombos2) == 0:
            raise ValueError("No valid non-overlapping hand combinations exist")
        # Build base deck once and remove any preset board cards outside the hot loop
        deck = Deck()
        for card in boardCards:
            if card in deck.cards:
                deck.cards.remove(card)
        baseCards = deck.cards
        cardsNeeded = 5 - len(boardCards)
        for iteration in range(iterations):
            # 1. Sample non-overlapping hole cards
            combo1 = random.choice(newCombos1)
            combo2 = random.choice(newCombos2)
            # Cap retries to prevent an infinite loop on 100% overlapping ranges (e.g., AsAh vs AsAh)
            attempts = 0
            maxAttempts = 1000
            while combo2[0] in combo1 or combo2[1] in combo1:
                attempts += 1
                if attempts >= maxAttempts:
                    raise ValueError("No valid non-overlapping hand combinations exist")
                combo2 = random.choice(newCombos2)
            # 2. Filter out the 4 hole cards from the pre-built base deck
            deadCards = set(combo1 + combo2)
            remainingCards = []
            for card in baseCards:
                if card not in deadCards:
                    remainingCards.append(card)
            # 3. Complete the 5-card board by sampling only the missing cards
            board = CommunityCards()
            if self.communityCards is not None:
                board.communityCards.extend(self.communityCards.communityCards)
            board.communityCards.extend(random.sample(remainingCards, cardsNeeded))
            # 4. Build hands
            hand1 = Hand()
            hand2 = Hand()
            hand1.hand.extend(combo1)
            hand2.hand.extend(combo2)
            # 5. Evaluate and score result
            evaluator1 = HandEvaluator(hand1, board)
            evaluator2 = HandEvaluator(hand2, board)
            result = evaluator1.compareHands(evaluator2)
            if result == "Hand 1 wins":
                wins1 += 1
            elif result == "Hand 2 wins":
                wins2 += 1
            else:
                ties += 1
        # 6. Compute final equity proportions
        equity1 = (wins1 + 0.5 * ties) / iterations
        equity2 = (wins2 + 0.5 * ties) / iterations
        return (equity1, equity2)