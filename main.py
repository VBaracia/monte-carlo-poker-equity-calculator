from deck import Deck
from hand import Hand
from community_cards import CommunityCards
from hand_evaluator import HandEvaluator

# Creates the deck, hands, community cards, and burn pile
deck = Deck()
hand1 = Hand()
hand2 = Hand()
communityCards = CommunityCards()
burn = []

# Deals the hand and community cards
deck.shuffle()
hand1.dealHand(deck)
hand2.dealHand(deck)
hand1.dealHand(deck)
hand2.dealHand(deck)
print(hand1)
print(hand2)
burn.append(deck.deal())
communityCards.dealFlop(deck)
burn.append(deck.deal())
communityCards.dealTurn(deck)
burn.append(deck.deal())
communityCards.dealRiver(deck)
print(communityCards)

# Creates an evaluator for both hands
evaluator1 = HandEvaluator(hand1, communityCards)
evaluator2 = HandEvaluator(hand2, communityCards)

# Evaluates both hands, and compares them
print(evaluator1.evaluateHand())
print(evaluator2.evaluateHand())
print(evaluator1.compareHands(evaluator2))