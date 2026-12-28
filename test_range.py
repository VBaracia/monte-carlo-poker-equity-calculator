from range import Range
from card import Card

# Verifies that single pocket pair tokens parse correctly and generate 6 suit combinations (e.g., "JJ" -> 6 combos)
def test_add_token_pocket_pairs():
    myRange = Range()
    assert myRange.addToken("JJ") == True
    assert len(myRange) == 6


# Verifies that single suited hand tokens parse correctly and generate 4 suit combinations (e.g., "AKs" -> 4 combos)
def test_add_token_suited_cards():
    myRange = Range()
    assert myRange.addToken("AKs") == True
    assert len(myRange) == 4


# Verifies that single offsuit hand tokens parse correctly and generate 12 suit combinations (e.g., "AKo" -> 12 combos)
def test_add_token_offsuit_cards():
    myRange = Range()
    assert myRange.addToken("AKo") == True
    assert len(myRange) == 12

# Verifies plus notation for pocket pairs expands up through Aces (JJ, QQ, KK, AA -> 24 combos)
def test_add_token_plus_pairs():
    myRange = Range()
    assert myRange.addToken("JJ+") == True
    assert len(myRange) == 24


# Verifies plus notation for suited hands expands kicker up through Ace (AQs, AKs -> 8 combos)
def test_add_token_plus_suited():
    myRange = Range()
    assert myRange.addToken("AQs+") == True
    assert len(myRange) == 8


# Verifies plus notation for offsuit hands expands kicker up through Ace (ATo, AJo, AQo, AKo -> 48 combos)
def test_add_token_plus_offsuit():
    myRange = Range()
    assert myRange.addToken("ATo+") == True
    assert len(myRange) == 48


# Verifies standard dash interval for pocket pairs generates 54 combos (22 through TT -> 9 pairs * 6)
def test_add_token_dash_pairs():
    myRange = Range()
    assert myRange.addToken("22-TT") == True
    assert len(myRange) == 54


# Verifies inverted dash interval for pocket pairs handles bounds correctly and yields identical 54 combos (TT-22 -> 54 combos)
def test_add_token_dash_pairs_inverted():
    myRange = Range()
    assert myRange.addToken("TT-22") == True
    assert len(myRange) == 54


# Verifies dash interval for suited hands expands kicker bounds correctly (A2s through A5s -> 4 hands * 4 = 16 combos)
def test_add_token_dash_suited():
    myRange = Range()
    assert myRange.addToken("A2s-A5s") == True
    assert len(myRange) == 16


# Verifies dash interval for offsuit hands expands kicker bounds correctly (ATo through AQo -> 3 hands * 12 = 36 combos)
def test_add_token_dash_offsuit():
    myRange = Range()
    assert myRange.addToken("ATo-AQo") == True
    assert len(myRange) == 36


# Verifies full range string parsing across multi-token inputs (JJ+, AQs+, 22-TT, A2s-A5s -> 102 combos)
def test_range_parser_multi_token():
    myRange = Range()
    assert myRange.rangeParser("JJ+, AQs+, 22-TT, A2s-A5s") == True
    assert len(myRange) == 102


# Verifies overlapping tokens correctly deduplicate combos in the internal set (QQ+ overlapping JJ+ yields 24 combos)
def test_range_parser_deduplication():
    myRange = Range()
    assert myRange.rangeParser("QQ+, JJ+") == True
    assert len(myRange) == 24


# Verifies whitespace trimming and trailing empty token handling (e.g., " JJ+ ,  AQs+ , " -> 32 combos)
def test_range_parser_whitespace_and_empty_tokens():
    myRange = Range()
    assert myRange.rangeParser(" JJ+ ,  AQs+ , ") == True
    assert len(myRange) == 32


# Verifies parser returns False when encountering invalid token formats within a range string
def test_range_parser_invalid_tokens():
    myRange = Range()
    assert myRange.rangeParser("JJ+, XYZ, 22-TT") == False


# Verifies that removing a single dead card correctly prunes 3 blocked combos (24 -> 21)
def test_remove_dead_card_single():
    myRange = Range()
    cards = set()
    card1 = Card("Hearts", "Ace")
    myRange.rangeParser("JJ+")   # 24 total combos (6 JJ, 6 QQ, 6 KK, 6 AA)
    cards.add(card1)
    myRange.removeDeadCards(cards)
    assert len(myRange) == 21    # 3 AA combos removed due to Ace of Hearts


# Verifies that filtering a 3-card board removes 3 combos per matching rank (24 -> 15)
def test_remove_dead_cards_board():
    myRange = Range()
    cards = set()
    card1 = Card("Spades", "Ace")
    card2 = Card("Spades", "King")
    card3 = Card("Spades", "Queen")
    cards.add(card1)
    cards.add(card2)
    cards.add(card3)
    myRange.rangeParser("JJ+")   # 24 total combos (6 JJ, 6 QQ, 6 KK, 6 AA)
    myRange.removeDeadCards(cards)
    assert len(myRange) == 15    # 3 combos removed each from AA, KK, and QQ (JJ untouched)


# Verifies that passing a concatenated board string (e.g., "AsKsQs") correctly parses and prunes blocked combos (24 -> 15)
def test_remove_dead_cards_string_board():
    myRange = Range()
    deadCards = "AsKsQs"
    myRange.rangeParser("JJ+")
    myRange.removeDeadCards(deadCards)
    assert len(myRange) == 15


# Verifies that passing a list of 2-character card strings (e.g., ["As", "Ks"]) correctly filters matching combos (24 -> 18)
def test_remove_dead_cards_string_list():
    myRange = Range()
    deadCards = ["As", "Ks"]
    myRange.rangeParser("JJ+")
    myRange.removeDeadCards(deadCards)
    assert len(myRange) == 18


# Verifies that removing dead cards not present in the active range leaves the range unmodified (24 -> 24)
def test_remove_dead_cards_disjoint():
    myRange = Range()
    deadCards = "2c3d4h"
    myRange.rangeParser("JJ+")
    myRange.removeDeadCards(deadCards)
    assert len(myRange) == 24


# Verifies that passing an empty input container safely leaves the active range unmodified (24 -> 24)
def test_remove_dead_cards_empty():
    myRange = Range()
    deadCards = []
    myRange.rangeParser("JJ+")
    myRange.removeDeadCards(deadCards)
    assert len(myRange) == 24


# Verifies an empty Range object returns 0.0% coverage
def test_get_percentage_empty():
    myRange = Range()
    assert myRange.getPercentage() == 0.0


# Verifies a known range ("JJ+" = 24 combos) returns ~1.81% (24 / 1326)
def test_get_percentage_known_range():
    myRange = Range()
    myRange.rangeParser("JJ+")
    assert myRange.getPercentage() == 1.81


# Verifies populating all 1,326 combinations returns 100.0% coverage
def test_get_percentage_full_range():
    myRange = Range()
    myRange.combos = myRange.generateAllCombos()
    assert myRange.getPercentage() == 100.0    


# Verifies merging two distinct ranges combines all unique combinations
def test_merge_range_disjoint():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AA")
    range2.rangeParser("KK")
    range1.mergeRange(range2)
    assert len(range1) == 12


# Verifies merging overlapping ranges does not duplicate shared combinations
def test_merge_range_overlapping():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("JJ+")
    range2.rangeParser("TT+")
    range1.mergeRange(range2)
    assert len(range1) == 30


# Verifies merging into or from an empty range behaves as expected
def test_merge_range_with_empty():
    range1 = Range()
    range2 = Range()
    range2.rangeParser("AA")
    range1.mergeRange(range2)
    assert len(range1) == 6


# Verifies subtracting an overlapping range leaves only non-shared combinations (JJ+ minus QQ+ leaves 6 JJ combos)
def test_subtract_range_overlapping():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("JJ+")
    range2.rangeParser("QQ+")
    range1.subtractRange(range2)
    assert len(range1) == 6


# Verifies subtracting a disjoint range leaves the original range untouched
def test_subtract_range_disjoint():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AA")
    range2.rangeParser("KK")
    range1.subtractRange(range2)
    assert len(range1) == 6


# Verifies subtracting an identical range clears all combinations
def test_subtract_range_identical():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("TT+")
    range2.rangeParser("TT+")
    range1.subtractRange(range2)
    assert len(range1) == 0


# Verifies subtracting an empty range from a populated range causes no changes
def test_subtract_range_empty():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AKs")
    range1.subtractRange(range2)
    assert len(range1) == 4


# Verifies intersecting overlapping ranges retains only shared combinations (88+ intersected with TT+ leaves TT+)
def test_intersect_range_overlapping():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("88+")
    range2.rangeParser("TT+")
    range1.intersectRange(range2)
    assert len(range1) == 30


# Verifies intersecting disjoint ranges results in an empty range
def test_intersect_range_disjoint():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AA")
    range2.rangeParser("KK")
    range1.intersectRange(range2)
    assert len(range1) == 0


# Verifies intersecting identical ranges leaves the range unchanged
def test_intersect_range_identical():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("JJ+")
    range2.rangeParser("JJ+")
    range1.intersectRange(range2)
    assert len(range1) == 24


# Verifies intersecting with an empty range reduces the target range to empty
def test_intersect_range_empty():
    range1 = Range()
    range2 = Range()
    range1.rangeParser("AKs")
    range1.intersectRange(range2)
    assert len(range1) == 0


# Verifies inverting an empty range yields all 1,326 possible preflop combinations
def test_invert_range_empty():
    range1 = Range()
    range1.invertRange()
    assert len(range1) == 1326


# Verifies inverting a complete range of 1,326 combinations results in an empty range
def test_invert_range_full():
    range1 = Range()
    range1.combos = range1.generateAllCombos()
    range1.invertRange()
    assert len(range1) == 0


# Verifies inverting a range containing AA (6 combos) leaves 1,320 combinations
def test_invert_range_partial():
    myRange = Range()
    myRange.rangeParser("AA")
    myRange.invertRange()
    assert len(myRange) == 1320


# Verify that an uninitialized range with no active hands serializes to an empty string
def test_serialize_empty_range():
    myRange = Range()
    assert myRange.serializeRange() == ""


# Verify serialization of an isolated pocket pair token
def test_serialize_single_pocket_pair():
    myRange = Range()
    myRange.rangeParser("99")
    assert myRange.serializeRange() == "99"


# Verify serialization of an isolated suited hand token
def test_serialize_single_suited_combo():
    myRange = Range()
    myRange.rangeParser("A7s")
    assert myRange.serializeRange() == "A7s"


# Verify serialization of an isolated offsuit hand token
def test_serialize_single_offsuit_combo():
    myRange = Range()
    myRange.rangeParser("KQo")
    assert myRange.serializeRange() == "KQo"


# Verify pocket pairs running up to Ace compress into a plus sequence ('JJ+')
def test_serialize_pair_plus_sequence():
    myRange = Range()
    myRange.rangeParser("JJ")
    myRange.rangeParser("QQ")
    myRange.rangeParser("KK")
    myRange.rangeParser("AA")
    assert myRange.serializeRange() == "JJ+"


# Verify bounded pocket pair runs compress into a dash sequence ('22-55')
def test_serialize_pair_dash_sequence():
    myRange = Range()
    myRange.rangeParser("22")
    myRange.rangeParser("33")
    myRange.rangeParser("44")
    myRange.rangeParser("55")
    assert myRange.serializeRange() == "22-55"


# Verify suited kicker sequences running to the card below the high card compress to plus notation ('ATs+')
def test_serialize_suited_plus_sequence():
    myRange = Range()
    myRange.rangeParser("ATs")
    myRange.rangeParser("AJs")
    myRange.rangeParser("AQs")
    myRange.rangeParser("AKs")
    assert myRange.serializeRange() == "ATs+"


# Verify bounded suited kicker sequences compress into dash notation ('A2s-A5s')
def test_serialize_suited_dash_sequence():
    myRange = Range()
    myRange.rangeParser("A2s")
    myRange.rangeParser("A3s")
    myRange.rangeParser("A4s")
    myRange.rangeParser("A5s")
    assert myRange.serializeRange() == "A2s-A5s"


# Verify offsuit kicker sequences running to the card below the high card compress to plus notation ('KTo+')
def test_serialize_offsuit_plus_sequence():
    myRange = Range()
    myRange.rangeParser("KTo")
    myRange.rangeParser("KJo")
    myRange.rangeParser("KQo")
    assert myRange.serializeRange() == "KTo+"


# Verify bounded offsuit kicker sequences compress into dash notation ('K2o-K4o')
def test_serialize_offsuit_dash_sequence():
    myRange = Range()
    myRange.rangeParser("K2o")
    myRange.rangeParser("K3o")
    myRange.rangeParser("K4o")
    assert myRange.serializeRange() == "K2o-K4o"


# Verify correct ordering and comma-space formatting across pairs, suited, and offsuit categories
def test_serialize_mixed_complex_range():
    myRange = Range()
    myRange.rangeParser("88+")
    myRange.rangeParser("AJs+")
    myRange.rangeParser("KQs")
    myRange.rangeParser("AQo+")
    assert myRange.serializeRange() == "88+, AJs+, KQs, AQo+"


# Verify that a 100% active matrix (1,326 combos) compresses into standard canonical high-card sequences
def test_serialize_full_range_100_percent():
    myRange = Range()
    myRange.combos = myRange.generateAllCombos()
    expected = (
        "22+, "
        "A2s+, K2s+, Q2s+, J2s+, T2s+, 92s+, 82s+, 72s+, 62s+, 52s+, 42s+, 32s, "
        "A2o+, K2o+, Q2o+, J2o+, T2o+, 92o+, 82o+, 72o+, 62o+, 52o+, 42o+, 32o"
    )
    assert myRange.serializeRange() == expected


# Verify round-trip parity where parsing a range string and re-serializing it produces identical output
def test_round_trip_parse_and_serialize():
    input_str = "88+, AJs+, KQs, AQo+"
    myRange = Range()
    myRange.rangeParser(input_str)
    assert myRange.serializeRange() == input_str


# Verifies unmodified 2-card hands (e.g., "AK") expand to all 16 suited and offsuit combinations
def test_range_parser_unmodified():
    myRange = Range()
    myRange.rangeParser("AK")
    assert len(myRange.combos) == 16


# Verifies wildcard tokens ("random") generate the full universe of 1,326 starting hands
def test_range_parser_random():
    myRange = Range()
    myRange.rangeParser("random")
    assert len(myRange.combos) == 1326


# Verifies pocket pairs with invalid 's' or 'o' suffixes (e.g., "AAs", "AAo") return False and add no combos
def test_range_parser_invalid_pair_suffix():
    range1 = Range()
    range2 = Range()
    assert range1.rangeParser("AAs") is False
    assert range2.rangeParser("AAo") is False
    assert len(range1.combos) == 0 and len(range2.combos) == 0