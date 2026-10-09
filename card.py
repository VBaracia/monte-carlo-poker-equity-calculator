class Card:
    
    # Initializes a Card object
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    # Returns a readable representation of the card
    def __str__(self):
        return f"{self.rank} of {self.suit}"