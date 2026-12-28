from card import Card
from deck import Deck


# For clarity, combos is the name for starting hands
class Range:
    RANK_MAP = {
        'A': 'Ace',
        'K': 'King',
        'Q': 'Queen',
        'J': 'Jack',
        'T': '10',
        '9': '9',
        '8': '8',
        '7': '7',
        '6': '6',
        '5': '5',
        '4': '4',
        '3': '3',
        '2': '2'
    }

    INVERSE_RANK_MAP = {
        'Ace': 'A',
        'King': 'K',
        'Queen': 'Q',
        'Jack': 'J',
        '10': 'T',
        '9': '9',
        '8': '8',
        '7': '7',
        '6': '6',
        '5': '5',
        '4': '4',
        '3': '3',
        '2': '2'
    }

    SUIT_MAP = {
        's': 'Spades',
        'c': 'Clubs',
        'h': 'Hearts',
        'd': 'Diamonds'
    }


    #Initializes an internal container to store active 2-card tuples.
    def __init__(self):
        self.combos = set()


    # Creates all possible combos, and adds them to list
    def generateAllCombos(self):
        allCombos = set()
        deck = Deck()
        for i in range(0, 51):
            for j in range(i + 1, 52):
                card1 = deck.cards[i]
                card2 = deck.cards[j]
                
                # Sort cards so higher rank comes first
                if Deck.RANKS.index(card1.rank) >= Deck.RANKS.index(card2.rank):
                    pair = (card1, card2)
                else:
                    pair = (card2, card1)
                    
                allCombos.add(pair)
        return allCombos


    # Takes two Card parameters
    # Formats them into a standard sorted 2-card tuple
    # Safely adds them to self.combos without creating duplicates
    def addCombo(self, card1, card2):
        if Deck.RANKS.index(card1.rank) >= Deck.RANKS.index(card2.rank):
            pair = (card1, card2)
        else:
            pair = (card2, card1)
        self.combos.add(pair)


    # Takes two Card parameters
    # Formats them into a standard sorted 2-card tuple
    # Safely removes them from self.combos
    def removeCombo(self, card1, card2):
        if Deck.RANKS.index(card1.rank) >= Deck.RANKS.index(card2.rank):
            pair = (card1, card2)
        else:
            pair = (card2, card1)
        self.combos.discard(pair)


    # Returns the total number of hand combinations currently in the range
    def __len__(self):
        return len(self.combos)


    # Takes a rank parameter
    # Makes all possible pocket pairs, and adds them to combo
    def pocketPairGenerator(self, rank):
        for i in range(0,3):
            for j in range(i + 1, 4):
                card1 = Card(Deck.SUITS[i], rank)
                card2 = Card(Deck.SUITS[j], rank)
                self.addCombo(card1, card2)


    # Takes two rank parameters
    # Makes all possible suited combos, and adds them to combo
    def suitedComboGenerator(self, rank1, rank2):
        for i in range(4):
                card1 = Card(Deck.SUITS[i], rank1)
                card2 = Card(Deck.SUITS[i], rank2)
                self.addCombo(card1, card2)


    # Takes two rank parameters
    # Makes all possible offsuit combos, and adds them to combo
    def offsuitComboGenerator(self, rank1, rank2):
        for i in range(4):
            for j in range(4):
                if i != j:
                    card1 = Card(Deck.SUITS[i], rank1)
                    card2 = Card(Deck.SUITS[j], rank2)
                    self.addCombo(card1, card2)


    # Parses exact hand tokens ("JJ", "AKs", "AJo") and plus ranges ("JJ+", "AQs+")
    # Validates rank characters and routes tokens to corresponding generators
    def addToken(self, token):
        length = len(token)
        # Handle wildcard tokens ("random") by populating all 1,326 unique starting hands
        if token.lower() == "random":
            self.combos.update(self.generateAllCombos())
            return True
        # Reject tokens shorter than 2 characters or with invalid rank shorthand
        if length < 2 or token[0] not in self.RANK_MAP or token[1] not in self.RANK_MAP:
            return False
        # Delegate range notation (containing '-') to addDashToken
        if '-' in token:
            return self.addDashToken(token)
        # Delegate plus tokens (ending in '+') to addPlusToken
        if token.endswith('+'):
            return self.addPlusToken(token)
        # Handle exact 2-character pocket pairs (e.g., "JJ")
        if length == 2 and token[0] == token[1]:
            rank = self.RANK_MAP[token[0]]
            self.pocketPairGenerator(rank)
            return True
        # Handle exact 2-character unmodified hands (e.g., "AK") by adding all 4 suited and 12 offsuit combos
        elif length == 2 and token[0] != token[1]:
            rank1 = self.RANK_MAP[token[0]]
            rank2 = self.RANK_MAP[token[1]]
            self.suitedComboGenerator(rank1, rank2)
            self.offsuitComboGenerator(rank1, rank2)
            return True
        # Handle exact 3-character suited ("AKs") or offsuit ("AKo") combos
        elif length == 3:
            # Reject invalid suited/offsuit suffixes on pocket pairs (e.g., "AAs", "AAo")
            if token[0] == token[1]:
                return False
            if token[2] == 's':
                rank1 = self.RANK_MAP[token[0]]
                rank2 = self.RANK_MAP[token[1]]
                self.suitedComboGenerator(rank1, rank2)
                return True
            elif token[2] == 'o':
                rank1 = self.RANK_MAP[token[0]]
                rank2 = self.RANK_MAP[token[1]]
                self.offsuitComboGenerator(rank1, rank2)
                return True
            else:
                return False
        # Return False for unhandled formats or invalid token lengths
        else:
            return False


    # Parse plus-notation tokens (e.g., "JJ+", "AQs+", "ATo+") and expand them into hand combos up to Ace or the primary rank.
    def addPlusToken(self, token):
        # Expand pocket pair ranges (e.g., "JJ+" -> JJ, QQ, KK, AA)
        # Map shorthand to internal rank and locate starting index in Deck.RANKS
        # Loop upward from the base pair rank through Ace
        if token[0] == token[1]:
            rank = self.RANK_MAP[token[0]]
            startIndex = Deck.RANKS.index(rank)
            for i in range(startIndex, len(Deck.RANKS)):
                self.pocketPairGenerator(Deck.RANKS[i])
            return True
        # Expand suited non-pair ranges (e.g., "AQs+" -> AQs, AKs)
        # Map high card (token[0]) and starting kicker (token[1])
        # Set loop bounds: start at kicker rank and stop right before high card rank    
        # Generate suited combos for each kicker rank step
        elif token[2] == 's':
            rank1 = self.RANK_MAP[token[0]]
            rank2 = self.RANK_MAP[token[1]]
            startIndex = Deck.RANKS.index(rank2)
            endIndex = Deck.RANKS.index(rank1)
            for i in range(startIndex, endIndex):
                self.suitedComboGenerator(rank1, Deck.RANKS[i])
            return True
        # Expand offsuit non-pair ranges (e.g., "ATo+" -> ATo, AJo, AQo, AKo)
        # Generate offsuit combos for each kicker rank step up to high card
        elif token[2] == 'o':
            rank1 = self.RANK_MAP[token[0]]
            rank2 = self.RANK_MAP[token[1]]
            startIndex = Deck.RANKS.index(rank2)
            endIndex = Deck.RANKS.index(rank1)
            for i in range(startIndex, endIndex):
                self.offsuitComboGenerator(rank1, Deck.RANKS[i])
            return True
        # Return False if the token suffix or structure is unrecognized
        else:
            return False


    # Parses dash-separated range notation (e.g., "22-TT", "A2s-A5s", "ATo-AQo")
    # Validates bounds, handles inverted ranges, and delegates combo generation
    def addDashToken(self, token):
        # Split on hyphen and ensure strictly two subtokens exist
        # Reject if either subtoken is under length or contains invalid rank shorthand
        listOfTokens = token.split("-")
        if len(listOfTokens) != 2:
            return False
        startToken = listOfTokens[0]
        endToken = listOfTokens[1]
        if len(startToken) < 2 or startToken[0] not in self.RANK_MAP or startToken[1] not in self.RANK_MAP or len(endToken) < 2 or endToken[0] not in self.RANK_MAP or endToken[1] not in self.RANK_MAP:
                    return False
        # Process pocket pair ranges (e.g., "22-TT" or inverted "TT-22")
        # Map shorthand characters to internal rank names
        # Set inclusive bounds using min/max so range direction does not matter
        # Generate pocket pairs for each rank within the interval
        if startToken[0] == startToken[1] and endToken[0] == endToken[1]:
            rank1 = self.RANK_MAP[startToken[0]]
            rank2 = self.RANK_MAP[endToken[0]]
            startIndex = min(Deck.RANKS.index(rank1), Deck.RANKS.index(rank2))
            endIndex = max(Deck.RANKS.index(rank1), Deck.RANKS.index(rank2))
            for i in range(startIndex, endIndex + 1):
                self.pocketPairGenerator(Deck.RANKS[i])
            return True
        # Process non-pair ranges with matching high card and suit format (e.g., "A2s-A5s", "ATo-AQo")
        # Look up internal names for high card and both kicker ranks
        # Determine inclusive kicker index bounds
        # Generate suited combos across the kicker interval
        # Generate offsuit combos across the kicker interval
        elif len(startToken) == 3 and len(endToken) == 3 and startToken[0] == endToken[0] and startToken[2] == endToken[2]:
            rank1 = self.RANK_MAP[startToken[0]]
            rank2 = self.RANK_MAP[startToken[1]]
            rank3 = self.RANK_MAP[endToken[1]]
            startIndex = min(Deck.RANKS.index(rank2), Deck.RANKS.index(rank3))
            endIndex = max(Deck.RANKS.index(rank2), Deck.RANKS.index(rank3))
            if startToken[2] == 's':
                for i in range(startIndex, endIndex + 1):
                    self.suitedComboGenerator(rank1, Deck.RANKS[i])
                return True
            elif startToken[2] == 'o':
                for i in range(startIndex, endIndex + 1):
                    self.offsuitComboGenerator(rank1, Deck.RANKS[i])
                return True 
        # Return False for mismatched token formats, invalid lengths, or unsupported syntax  
        else: 
            return False


    # Parses a full comma-separated range string (e.g., "JJ+, AQs+, 22-TT")
    # Cleans whitespace, skips empty segments, and tracks token execution
    def rangeParser(self, string):
        listOfTokens = string.split(",")
        for token in listOfTokens:
            cleanToken = token.strip()
            # Skip empty entries (handles trailing commas like "JJ+, ")
            if cleanToken == "":
                continue
            # Parse token and return False if any single token fails validation
            if self.addToken(cleanToken) == False:
                return False
        return True


    # Filters out combinations containing any dead or board cards from the active range (Blocker Math)
    # Accepts Card objects, card string lists (e.g., ["As", "Kh"]), or board strings (e.g., "AsKh7d")
    def removeDeadCards(self, deadCards):
        # Normalize input into a set of Card objects for O(1) set lookups
        deadCardsSet = self.normalizeCards(deadCards)
        newCombo = set()
        for combo in self.combos:
            # Keep combo only if both card1 and card2 are free of dead cards
            if combo[0] not in deadCardsSet and combo[1] not in deadCardsSet:
                    newCombo.add(combo)
        # Update range combos with filtered set to safely avoid iteration mutation errors
        self.combos = newCombo


    # Normalizes flexible dead card inputs (strings, string lists, or Card objects) into a standard set of Card instances
    # Converts 2-character card tokens (e.g., "As") and concatenated strings (e.g., "AsKh7d") using internal rank/suit mappings
    def normalizeCards(self, deadCards):
        deadCardsSet = set()
        # Slice concatenated board strings (e.g., "AsKh7d") into 2-character tokens
        if isinstance(deadCards, str):
            listOfCards = [deadCards[i:i+2] for i in range(0, len(deadCards), 2)]
        else:
            listOfCards = deadCards
        for cards in listOfCards:
            # Pass existing Card objects through directly
            if isinstance(cards, Card):
                deadCardsSet.add(cards)
            # Parse 2-character shorthand strings into Card objects
            elif isinstance(cards, str) and len(cards) == 2:
                rank = self.RANK_MAP[cards[0]]
                suit = self.SUIT_MAP[cards[1]]
                newCard = Card(suit, rank)
                deadCardsSet.add(newCard)
        return deadCardsSet  


    # Calculates the percentage of all 1,326 possible preflop combinations represented by the active range
    # Returns the percentage rounded to two decimal places
    def getPercentage(self):
        percentage = round((len(self.combos) / 1326) * 100, 2)
        return percentage


    # Merges all combinations from another Range into this range (Set Union)
    # Modifies self.combos in-place, automatically ignoring duplicate combinations
    def mergeRange(self, other):
        self.combos |= other.combos


    # Removes all combinations found in another Range from this range (Set Difference)
    def subtractRange(self, other):
        self.combos -= other.combos


    # Retains only the combinations present in both this range and another range (Set Intersection)
    def intersectRange(self, other):
        self.combos &= other.combos

    # Inverts the range against the complete universe of 1,326 card combinations (Set Complement)
    def invertRange(self):
        invertedCombos = self.generateAllCombos() - self.combos
        self.combos = invertedCombos


    # Iterates over active combinations, converts them into standard 169 grid hand tokens,
    # and returns a set containing only fully present hand tokens (6/6 pairs, 4/4 suited, 12/12 offsuit)
    def getActiveHandTokens(self):
        tokenCounts = {}
        # Categorize each active combo into its canonical matrix hand token
        for combos in self.combos:
            rank1 = self.INVERSE_RANK_MAP[combos[0].rank]
            rank2 = self.INVERSE_RANK_MAP[combos[1].rank]
            # Identify pocket pair vs suited vs offsuit
            if rank1 == rank2:
                tokenString = str(rank1) + str(rank2)
            else: 
                if combos[0].suit == combos[1].suit:
                    tokenString = str(rank1) + str(rank2) + "s"
                else:
                    tokenString = str(rank1) + str(rank2) + "o"
            # Tally occurrences of each hand token
            if tokenString not in tokenCounts:
                tokenCounts[tokenString] = 1
            else: 
                tokenCounts[tokenString] += 1
        fullTokens = set()
        # Collect tokens that contain 100% of their required total combinations
        for token, count in tokenCounts.items():
            if len(token) == 2 and count == 6:
                fullTokens.add(token)
            elif len(token) == 3 and token[2] == 's' and count == 4:
                fullTokens.add(token)
            elif len(token) == 3 and token[2] == 'o' and count == 12:
                fullTokens.add(token)
        return fullTokens


    # Compresses active pocket pair tokens into standard range shorthand (e.g., "JJ+", "22-55", "99")
    # Groups consecutive rank indices into contiguous runs and formats them based on upper rank bound
    def compressPairs(self, fullTokens):
        pairTokens = set()
        tokenList = []
        # Filter active tokens for 2-character pocket pairs (e.g., "AA", "KK")
        for tokens in fullTokens:
            if len(tokens) == 2:
                pairTokens.add(tokens)
        # Convert pair rank characters into numerical indices from Deck.RANKS (0 = '2', 12 = 'Ace')        
        for tokens in pairTokens:
            rank = self.RANK_MAP[tokens[0]]
            rankIndex = Deck.RANKS.index(rank)
            tokenList.append(rankIndex)
        tokenList.sort()
        # Return early if no pocket pairs exist in the active range
        if not tokenList:
            return []
        # Group contiguous sequential rank indices into nested run lists (e.g., [[0, 1, 2, 3], [7]])
        runs = []
        currentRun = [tokenList[0]]
        for i in range(1, len(tokenList)):
            if tokenList[i] == tokenList[i - 1] + 1:
                currentRun.append(tokenList[i])
            else:
                runs.append(currentRun)
                currentRun = [tokenList[i]]
        runs.append(currentRun)
        # Format index runs into standard poker range notation
        formattedPairs = []
        for run in runs:
            smallestIndex = run[0]
            largestIndex = run[len(run) - 1]
            smallestToken = self.INVERSE_RANK_MAP[Deck.RANKS[smallestIndex]]
            largestToken = self.INVERSE_RANK_MAP[Deck.RANKS[largestIndex]]
            # Plus notation for runs ending at Ace (e.g., "JJ+")
            if len(run) > 1 and largestIndex == 12:
                string = str(smallestToken) + str(smallestToken) + '+'
                formattedPairs.append(string)
            # Dash range for bounded runs ending below Ace (e.g., "22-55")
            elif len(run) > 1 and largestIndex < 12:
                string = str(smallestToken) + str(smallestToken) + '-' + str(largestToken) + str(largestToken)
                formattedPairs.append(string)
            # Isolated pocket pair (e.g., "99")
            elif len(run) == 1:
                string = str(smallestToken) + str(smallestToken)
                formattedPairs.append(string)
        return formattedPairs


    # Compresses active non-pair tokens (suited or offsuit) into standard range shorthand (e.g., "AJs+", "A2s-A5s", "K9o")
    # Groups kickers by primary high card, chunking contiguous kicker sequences into runs
    def compressNonPairs(self, fullTokens, suitType):
        suitTokenDictionary = {}
        # Bucket kicker rank indices by primary high card for the target suit type ('s' or 'o')
        for tokens in fullTokens:
            if len(tokens) == 3 and tokens[2] == suitType:
                rank1 = tokens[0]
                rank2 = tokens[1]
                rank2 = self.RANK_MAP[rank2]
                rank2Index = Deck.RANKS.index(rank2)
                if rank1 in suitTokenDictionary:
                    suitTokenDictionary[rank1].append(rank2Index)
                else: 
                    suitTokenDictionary[rank1] = [rank2Index]
        formattedNonPairs = []

        # Iterate backwards through Deck.RANKS to process high cards in descending order (Ace down to 2)
        for rank in reversed(Deck.RANKS):
            highCardToken = self.INVERSE_RANK_MAP[rank]

            # Only process high cards that have active kicker combinations
            if highCardToken in suitTokenDictionary:
                kickerIndexes = suitTokenDictionary[highCardToken]
                kickerIndexes.sort()

                # Group contiguous sequential kicker indices into nested run lists (e.g., [[0, 1, 2, 3], [7]])
                runs = []
                currentRun = [kickerIndexes[0]]
                for i in range(1, len(kickerIndexes)):
                    if kickerIndexes[i] == kickerIndexes[i-1] + 1:
                        currentRun.append(kickerIndexes[i])
                    else: 
                        runs.append(currentRun)
                        currentRun = [kickerIndexes[i]]
                runs.append(currentRun)

                # Get numerical index of the primary high card (e.g., Ace = 12, King = 11)
                highCardIndex = Deck.RANKS.index(self.RANK_MAP[highCardToken])

                # Format kicker runs into standard poker range notation
                for run in runs:
                    smallestKickerIndex = run[0]
                    largestKickerIndex = run[len(run) - 1]
                    smallestKickerToken = self.INVERSE_RANK_MAP[Deck.RANKS[smallestKickerIndex]]
                    largestKickerToken = self.INVERSE_RANK_MAP[Deck.RANKS[largestKickerIndex]]
                    # Plus notation when kickers run up to the card immediately below the high card (e.g., "AJs+")
                    if len(run) > 1 and largestKickerIndex == highCardIndex - 1:
                        formatted = highCardToken + smallestKickerToken + suitType + '+'
                        formattedNonPairs.append(formatted)
                    # Dash notation for bounded kicker runs below the top rank (e.g., "A2s-A5s")
                    elif len(run) > 1 and largestKickerIndex < highCardIndex - 1:
                        formatted = highCardToken + smallestKickerToken + suitType + '-' + highCardToken + largestKickerToken + suitType
                        formattedNonPairs.append(formatted)
                    # Isolated non-pair token (e.g., "A7s")
                    elif len(run) == 1:
                        formatted = highCardToken + smallestKickerToken + suitType
                        formattedNonPairs.append(formatted)

        return formattedNonPairs


    # Master entry point: Serializes active range state into canonical grid string notation
    # Combines compressed pairs, suited non-pairs, and offsuit non-pairs into a single comma-separated string
    def serializeRange(self):
        activeTokens = self.getActiveHandTokens()
        pairs = self.compressPairs(activeTokens)
        suitedCombos = self.compressNonPairs(activeTokens, 's')
        nonSuitedCombos = self.compressNonPairs(activeTokens, 'o')
        allTokens = pairs + suitedCombos + nonSuitedCombos
        finalRange = ", ".join(allTokens)
        return finalRange
