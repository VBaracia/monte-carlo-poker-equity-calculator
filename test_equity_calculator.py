from card import Card
from community_cards import CommunityCards
from range import Range
from equity_calculator import EquityCalculator
import pytest

"""Verifies preflop Monte Carlo equity for pocket Aces vs pocket Kings.

Aces hold roughly ~82% equity against Kings preflop before the flop.
"""
def test_preflop_aa_vs_kk_equity():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AA")
    range2.rangeParser("KK")
    equityCalculator = EquityCalculator(range1, range2)
    equity1, equity2 = equityCalculator.calculateEquity()
    assert 0.80 <= equity1 <= 0.84
    assert 0.16 <= equity2 <= 0.20
    assert equity1 + equity2 == pytest.approx(1.0)


"""Verifies flop equity for top set of Aces vs a nut flush draw (KsQs).

Board: As 7s 2c
Player 1 holds top set (AA). Player 2 holds a 9-out nut flush draw.
Accounting for full house redraws and board-pairing spades, AA holds ~74% equity.
"""
def test_postflop_set_vs_flush_draw_equity():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AA")
    card1 = Card("Spades", "King")
    card2 = Card("Spades", "Queen")
    range2.combos = {(card1, card2)}
    flop = CommunityCards()
    card3 = Card("Spades", "Ace")
    card4 = Card("Spades", "7")
    card5 = Card("Clubs", "2")
    flop.communityCards.append(card3)
    flop.communityCards.append(card4)
    flop.communityCards.append(card5)
    equityCalculator = EquityCalculator(range1, range2, flop)
    equity1, equity2 = equityCalculator.calculateEquity()
    assert 0.72 <= equity1 <= 0.76
    assert 0.24 <= equity2 <= 0.28


"""Verifies turn equity when 4 community cards are already present.

Board: Kh 10d 4s 2c
Player 1 (KsKc) holds set of Kings.
Player 2 (QsJs) holds an open-ended straight draw with 8 clean outs (4 Aces, 4 Nines).
Player 2 equity: 8 / 44 remaining cards = ~18.18%. Player 1 equity: ~81.82%.
"""
def test_turn_set_vs_open_ended_straight_draw():
    range1 = Range()
    range2 = Range()
    card1 = Card("Spades", "King")
    card2 = Card("Clubs", "King")
    card3 = Card("Spades", "Queen")
    card4 = Card("Spades", "Jack")
    range1.combos = {(card1, card2)}
    range2.combos = {(card3, card4)}
    board = CommunityCards()
    card5 = Card("Hearts", "King")
    card6 = Card("Diamonds", "10")
    card7 = Card("Spades", "4")
    card8 = Card("Clubs", "2")
    board.communityCards.append(card5)
    board.communityCards.append(card6)
    board.communityCards.append(card7)
    board.communityCards.append(card8)
    equityCalculator = EquityCalculator(range1, range2, board)
    equity1, equity2 = equityCalculator.calculateEquity()
    assert 0.80 <= equity1 <= 0.84
    assert 0.16 <= equity2 <= 0.20


"""Verifies engine behavior on a fully completed 5-card river board.

Board: Ah 7c 2d 4s 9h
Player 1 (AsKs) holds Pair of Aces.
Player 2 (QhQd) holds Pair of Queens.
Since no cards remain to be dealt, equity calculation must be 100% deterministic (1.0 vs 0.0).
"""
def test_river_already_complete():
    range1 = Range()
    range2 = Range()
    card1 = Card("Spades", "Ace")
    card2 = Card("Spades", "King")
    card3 = Card("Hearts", "Queen")
    card4 = Card("Diamonds", "Queen")
    range1.combos = {(card1, card2)}
    range2.combos = {(card3, card4)}
    board = CommunityCards()
    card5 = Card("Hearts", "Ace")
    card6 = Card("Clubs", "7")
    card7 = Card("Diamonds", "2")
    card8 = Card("Spades", "4")
    card9 = Card("Hearts", "9")
    board.communityCards.append(card5)
    board.communityCards.append(card6)
    board.communityCards.append(card7)
    board.communityCards.append(card8)
    board.communityCards.append(card9)
    equityCalculator = EquityCalculator(range1, range2, board)
    equity1, equity2 = equityCalculator.calculateEquity()
    assert equity1 == 1.0
    assert equity2 == 0.0


"""Verifies preflop equity and sampling stability for AKs vs QQ.

Tests that random combination selection and dead-card filtering operate
accurately across multi-combo suited and pocket-pair ranges (4x6 combos).
Preflop, AKs holds ~46.1% equity against QQ (~53.9%).
"""
def test_range_vs_range_preflop():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AKs")
    range2.rangeParser("QQ")
    equityCalculator = EquityCalculator(range1, range2)
    equity1, equity2 = equityCalculator.calculateEquity()
    assert 0.44 <= equity1 <= 0.48
    assert 0.52 <= equity2 <= 0.56
    assert equity1 + equity2 == pytest.approx(1.0)


"""Verifies that impossible matchups raise a ValueError instead of looping forever.

If both players are given the exact same single combo (AsAh vs AsAh), no
non-overlapping hole card pair exists, so calculateEquity must fail immediately.
"""
def test_impossible_matchup_raises_value_error():
    range1 = Range()
    range2 = Range()
    card1 = Card("Spades", "Ace")
    card2 = Card("Hearts", "Ace")
    range1.combos = {(card1, card2)}
    range2.combos = {(card1, card2)}
    equityCalculator = EquityCalculator(range1, range2)
    with pytest.raises(ValueError):
        equityCalculator.calculateEquity()