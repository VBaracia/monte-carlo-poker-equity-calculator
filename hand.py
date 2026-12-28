from deck import Deck

class Hand:
    
    # Initializes hand object
    def __init__(self):
        self.hand = []


    # Returns a readable representation of the hand
    def __str__(self):
        completeString = ""
        for card in self.hand:
            cardString = str(card)
            completeString += cardString + "\n"
        return completeString


    # Deals a card from deck to hand
    def dealHand(self, deck):
        self.hand.append(deck.deal())