from hand import Hand
from community_cards import CommunityCards
from deck import Deck
from card import Card

class HandEvaluator:
    
    # Initializes hand evaluator
    # Creates a list of community cards and cards in hand
    # Also creates two dictionaries: one for counting the ranks, and one for counting suits
    def __init__(self, hand, communityCards):
        self.cards = []
        self.cards.extend(communityCards.communityCards)
        self.cards.extend(hand.hand)
        # Creates a dictionary with all ranks starting at a value of 0
        self.rankCounts = dict.fromkeys(Deck.RANKS, 0)
        self.suitCounts = dict.fromkeys(Deck.SUITS, 0)


    # Counts the ranks of the cards
    def countRanks(self, cards):
        self.rankCounts = dict.fromkeys(Deck.RANKS, 0)
        for i in range(len(cards)):
            rank = cards[i].rank
            self.rankCounts[rank] += 1


    # Counts the suits of the cards
    def countSuits(self):
        self.suitCounts = dict.fromkeys(Deck.SUITS, 0)
        for i in range(len(self.cards)):
            suit = self.cards[i].suit
            self.suitCounts[suit] += 1

    
    # Checks what the High Card is
    # Returns a 32-bit integer score (0 if no high card)
    def checkHighCard(self):
        self.countRanks(self.cards)
        highCardList = []
        for key, value in self.rankCounts.items():
            if value == 1:
                index = Deck.RANKS.index(key)
                highCardList.append(index)
        finalHighCardList = []
        if len(highCardList) != 0:
            j = len(highCardList) - 1
            while len(finalHighCardList) < 5 and j >= 0:
                finalHighCardList.append(highCardList[j])
                j -= 1
        score = 0 
        shift = 16
        for i in range(len(finalHighCardList)):
            score += finalHighCardList[i] << shift
            shift -= 4
        return score


    # Checks if there is One Pair
    # Returns a 32-bit integer score (0 if no one pair)
    def checkOnePair(self):
        self.countRanks(self.cards)
        pair = None
        firstKicker = None
        secondKicker = None
        thirdKicker = None
        score = 0
        for key, value in self.rankCounts.items():
            if value == 2:
                pair = key
            if value == 1:
                firstKicker = key
        for key, value in self.rankCounts.items():
            if value == 1 and key != firstKicker:
                secondKicker = key
        for key, value in self.rankCounts.items(): 
            if value == 1 and key != firstKicker and key != secondKicker:
                thirdKicker = key
        if pair is not None and firstKicker is not None and secondKicker is not None and thirdKicker is not None:
            pairIndex = Deck.RANKS.index(pair)
            firstKickerIndex = Deck.RANKS.index(firstKicker)
            secondKickerIndex = Deck.RANKS.index(secondKicker)
            thirdKickerIndex = Deck.RANKS.index(thirdKicker)
            score = (1 << 20) + (pairIndex << 16) + (firstKickerIndex << 12) + (secondKickerIndex << 8) + (thirdKickerIndex << 4)
        return score


    # Checks if there is Two Pair
    # Returns a 32-bit integer score (0 if no two pair)
    def checkTwoPair(self):
        self.countRanks(self.cards)
        firstPair = None
        secondPair = None
        kicker = None
        score = 0
        for key, value in self.rankCounts.items():
            if value == 2:
                firstPair = key
        for key, value in self.rankCounts.items():
            if value == 2 and key != firstPair:
                secondPair = key
        for key, value in self.rankCounts.items():
            if value >= 1 and key != firstPair and key != secondPair:
                kicker = key
        if firstPair is not None and secondPair is not None and kicker is not None:
            firstPairIndex = Deck.RANKS.index(firstPair)
            secondPairIndex = Deck.RANKS.index(secondPair)
            kickerIndex = Deck.RANKS.index(kicker)
            score = (2 << 20) + (firstPairIndex << 16) + (secondPairIndex << 12) + (kickerIndex << 8)
        return score


    # Checks if there is Three of a Kind
    # Returns a 32-bit integer score (0 if no three of a kind)
    def checkThreeOfAKind(self):
        self.countRanks(self.cards)
        threeCards = None
        firstKicker = None
        secondKicker = None
        score = 0
        for key, value in self.rankCounts.items():
            if value == 3:
                threeCards = key
            if value >= 1 and value < 3:
                    firstKicker = key
        for key, value in self.rankCounts.items():
            if value >=1 and value < 3 and key != firstKicker:
                secondKicker = key
        if threeCards is not None and firstKicker is not None and secondKicker is not None:
            threeCardsIndex = Deck.RANKS.index(threeCards)
            firstKickerIndex = Deck.RANKS.index(firstKicker)
            secondKickerIndex = Deck.RANKS.index(secondKicker)
            score = (3 << 20) + (threeCardsIndex << 16) + (firstKickerIndex << 12) + (secondKickerIndex << 8)
        return score


    # Checks for a Straight in a given card list
    # Accepts 'cards' explicitly so checkStraightFlush can evaluate suit-filtered hands
    # Returns a 32-bit integer score (0 if no straight)
    def checkStraight(self, cards):
        self.countRanks(cards)
        count = 1
        straightList = []
        # Makes a list of the indexes of the ranks in the cards being evaluated
        for key, value in self.rankCounts.items():
            if value >= 1:
                index = Deck.RANKS.index(key)
                straightList.append(index)
        straightList.sort()
        highCardOfStraight = None
        for i in range(0, len(straightList) - 1):
            if straightList[i+1] == straightList[i] + 1:
                count += 1
            elif straightList[i+1] != straightList[i] + 1:
                count = 1
            if count >= 5:
                highCardOfStraight = straightList[i + 1]
        score = 0
        if highCardOfStraight is not None:
            score = (4 << 20) + (highCardOfStraight << 16)
            return score
        # Check for A-2-3-4-5 straight
        if 0 in straightList and 1 in straightList and 2 in straightList and 3 in straightList and 12 in straightList:
            score = (4 << 20) + (3 << 16)
        return score


    # Checks if there is a Flush
    # Returns a 32-bit integer score (0 if no flush)
    def checkFlush(self):
        self.countSuits()
        flushSuit = None
        for key, value in self.suitCounts.items():
            if value >= 5:
                flushSuit = key
        flushCards = []
        for i in range(len(self.cards)):
            if self.cards[i].suit == flushSuit:
                flushCards.append(self.cards[i])
        for i in range(len(flushCards)):
            flushCards[i] = Deck.RANKS.index(flushCards[i].rank)
        flushCards.sort()
        finalFlushCards = []
        if len(flushCards) != 0:
            j = len(flushCards) - 1
            while len(finalFlushCards) < 5:
                finalFlushCards.append(flushCards[j])
                j -= 1
        score = 0
        shift = 16
        for i in range(len(finalFlushCards)):
            score += finalFlushCards[i] << shift
            shift -= 4
        if score != 0:
            score += 5 << 20
        return score


    # Checks if there is a Full House
    # Returns a 32-bit integer score (0 if no full house)
    def checkFullHouse(self):
        self.countRanks(self.cards)
        tripKey = None
        twoKey = None
        score = 0
        for key, value in self.rankCounts.items():
            if value == 3:
                tripKey = key
        for key, value in self.rankCounts.items():
            if value >= 2 and key != tripKey:
                twoKey = key
        if tripKey is not None and twoKey is not None:
            tripKeyIndex = Deck.RANKS.index(tripKey)
            twoKeyIndex = Deck.RANKS.index(twoKey)
            score = (6 << 20) + (tripKeyIndex << 16) + (twoKeyIndex << 12)
        return score


    # Checks if there is a Four of a Kind
    # Returns a 32-bit integer score (0 if no four of a kind)
    def checkFourOfAKind(self):
        self.countRanks(self.cards)
        fourCards = None
        kicker = None
        score = 0
        for key, value in self.rankCounts.items():
            if value == 4:
                fourCards = key
            if value >= 1 and value < 4:
                kicker = key
        if fourCards is not None and kicker is not None:
            fourCardsIndex = Deck.RANKS.index(fourCards)
            kickerIndex = Deck.RANKS.index(kicker)
            score = (7 << 20) + (fourCardsIndex << 16) + (kickerIndex << 12)
        return score


    # Checks if there is a Straight Flush
    # Returns a 32-bit integer score (0 if no straight flush)
    def checkStraightFlush(self):
        flushCards = self.checkFlush()
        straightFlushSuit = None
        score = 0
        if flushCards != 0:
            for key, value in self.suitCounts.items():
                if value >= 5:
                    straightFlushSuit = key
            straightFlushCards = []
            for i in range(len(self.cards)):
                if self.cards[i].suit == straightFlushSuit:
                    straightFlushCards.append(self.cards[i])
            straightScore = self.checkStraight(straightFlushCards)
            if straightScore != 0:
                highStraightCard = (straightScore >> 16) & 0xF
                score = (8 << 20) + (highStraightCard << 16)
        return score
    

    # Checks if there is a Royal Flush
    # Returns a 32-bit integer score (0 if no royal flush)
    def checkRoyalFlush(self):
        scoreOfRoyalFlush = self.checkStraightFlush()
        score = 0
        scoreOfRoyalFlush = (scoreOfRoyalFlush >> 16) & 0xF
        if scoreOfRoyalFlush == 12:
            score = (9 << 20) + (scoreOfRoyalFlush << 16)
        return score


    # Method to identify what the hand is, and display it
    def evaluateHand(self):
        if self.checkRoyalFlush() != 0:
            return "Royal Flush"

        straightFlushScore = self.checkStraightFlush()
        if straightFlushScore != 0:
            return f"Straight Flush: {Deck.RANKS[(straightFlushScore >> 16) & 0xF]}-High"
        
        fourOfAKindScore = self.checkFourOfAKind()
        if fourOfAKindScore != 0:
            return f"Four of a Kind: {Deck.RANKS[(fourOfAKindScore >> 16) & 0xF]}s, {Deck.RANKS[(fourOfAKindScore >> 12) & 0xF]} Kicker"
        
        fullHouseScore = self.checkFullHouse()
        if fullHouseScore != 0:
            return f"Full House: {Deck.RANKS[(fullHouseScore >> 16) & 0xF]}s full of {Deck.RANKS[(fullHouseScore >> 12) & 0xF]}s"
        
        flushScore = self.checkFlush()
        if flushScore != 0:
            return f"Flush: {Deck.RANKS[(flushScore >> 16) & 0xF]}, {Deck.RANKS[(flushScore >> 12) & 0xF]}, {Deck.RANKS[(flushScore >> 8) & 0xF]}, {Deck.RANKS[(flushScore >> 4) & 0xF]}, {Deck.RANKS[(flushScore >> 0) & 0xF]}"
        
        straightScore = self.checkStraight(self.cards)
        if straightScore != 0:
            return f"Straight: {Deck.RANKS[(straightScore >> 16) & 0xF]}-High"
        
        threeOfAKindScore = self.checkThreeOfAKind()
        if threeOfAKindScore != 0:
            return f"Three of a Kind: {Deck.RANKS[(threeOfAKindScore >> 16) & 0xF]}s, {Deck.RANKS[(threeOfAKindScore >> 12) & 0xF]} and {Deck.RANKS[(threeOfAKindScore >> 8) & 0xF]} Kickers"
        
        twoPairScore = self.checkTwoPair()
        if twoPairScore != 0:
            return f"Two Pair: {Deck.RANKS[(twoPairScore >> 16) & 0xF]}s and {Deck.RANKS[(twoPairScore >> 12) & 0xF]}s, {Deck.RANKS[(twoPairScore >> 8) & 0xF]} Kicker"
        
        onePairScore = self.checkOnePair()
        if onePairScore != 0:
            return f"One Pair: {Deck.RANKS[(onePairScore >> 16) & 0xF]}s, {Deck.RANKS[(onePairScore >> 12) & 0xF]}, {Deck.RANKS[(onePairScore >> 8) & 0xF]}, {Deck.RANKS[(onePairScore >> 4) & 0xF]} Kickers"
        
        highCardScore = self.checkHighCard()
        if highCardScore != 0:
            return f"High Card: {Deck.RANKS[(highCardScore >> 16) & 0xF]}, {Deck.RANKS[(highCardScore >> 12) & 0xF]}, {Deck.RANKS[(highCardScore >> 8) & 0xF]}, {Deck.RANKS[(highCardScore >> 4) & 0xF]}, {Deck.RANKS[(highCardScore >> 0) & 0xF]}"


    #Method to identify the strength of the hand, and returns its integer value
    def strengthOfHand(self):
        royalFlushScore = self.checkRoyalFlush()
        if royalFlushScore != 0:
            return royalFlushScore

        straightFlushScore = self.checkStraightFlush()
        if straightFlushScore != 0:
            return straightFlushScore
        
        fourOfAKindScore = self.checkFourOfAKind()
        if fourOfAKindScore != 0:
            return fourOfAKindScore
        
        fullHouseScore = self.checkFullHouse()
        if fullHouseScore != 0:
            return fullHouseScore
        
        flushScore = self.checkFlush()
        if flushScore != 0:
            return flushScore
        
        straightScore = self.checkStraight(self.cards)
        if straightScore != 0:
            return straightScore
        
        threeOfAKindScore = self.checkThreeOfAKind()
        if threeOfAKindScore != 0:
            return threeOfAKindScore
        
        twoPairScore = self.checkTwoPair()
        if twoPairScore != 0:
            return twoPairScore
        
        onePairScore = self.checkOnePair()
        if onePairScore != 0:
            return onePairScore
        
        highCardScore = self.checkHighCard()
        if highCardScore != 0:
            return highCardScore


    # Method to compare two hands, and returns who the winner is
    def compareHands(self, evaluator2):
        hand1Strength = self.strengthOfHand()
        hand2Strength = evaluator2.strengthOfHand()

        # If hand1 beats hand2
        if hand1Strength > hand2Strength:
            return "Hand 1 wins"
        # If they have the same hand
        elif hand1Strength == hand2Strength:
            return "Tie"
        # Otherwise, hand 2 wins
        else:
            return "Hand 2 wins"