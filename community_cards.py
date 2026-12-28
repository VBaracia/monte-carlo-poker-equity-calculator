from deck import Deck

class CommunityCards:
    
    # Initializes communityCards object
    def __init__(self):
        self.communityCards = []


    # Returns a readable representation of the community cards
    def __str__(self):
        completeString = ""
        for card in self.communityCards:
            cardString = str(card)
            completeString += cardString + "\n"
        return completeString


    # Deals 3 cards from deck to community cards
    def dealFlop(self, deck):
        for i in range(3):
            self.communityCards.append(deck.deal())


    # Deals 1 card from deck to community cards
    def dealTurn(self, deck):
        self.communityCards.append(deck.deal())


    # Deals 1 card from deck to community cards
    def dealRiver(self, deck):
        self.communityCards.append(deck.deal())