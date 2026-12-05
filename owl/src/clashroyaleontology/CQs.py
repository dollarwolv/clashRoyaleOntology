from .schema import *
from .data import deck1
from collections import Counter

def cards_of_type(deck, card_type):
    return [card for card in deck.containsCard if card in card_type.instances()]


def card_names(cards):
    return sorted(card.name for card in cards)

def competency_questions():
    # 1 Is the deck balanced?
    print("\nCQ1: Balanced deck")
    print(deck1 in BalancedDeck.instances())

    # 2 Is the deck beatdown?
    print("\nCQ2: Beatdown deck")
    print(deck1 in BeatdownDeck.instances())
    
    
    
    #3 What change for beatdown
    print("\nCQ3: Modify deck into beatdown")
    original_cards = set(deck1.containsCard)
    beatdown_decks = list(BeatdownDeck.instances())

    if beatdown_decks:
        best_deck = min(beatdown_decks,key=lambda deck: len(original_cards - set(deck.containsCard)))
        best_cards = set(best_deck.containsCard)
        print("Suggested deck:", best_deck.name)
        print("Remove:", card_names(original_cards - best_cards))
        print("Add:", card_names(best_cards - original_cards))

    # 4 Which cards should be added for a balanced deck?
    print("\nCQ4: Complete a balanced deck")

    required_cards = {"Musketeer", "Arrows", "HogRider", "Cannon", "Skeletons"}

    for deck in BalancedDeck.instances():
        names = {card.name for card in deck.containsCard}

        if required_cards.issubset(names):
            print("Suggested deck:", deck.name)
            print("Add:", sorted(names - required_cards))
            
    # 5 hich cards target air?
    print("\nCQ5: Air-targeting cards")
    print(card_names(cards_of_type(deck1, AirTargetingCard)))

    # 6 Which cards are win conditions?
    print("\nCQ6: Win conditions")
    print(card_names(cards_of_type(deck1, WinConditionCard)))
    
    # 7 which cards fulfil balanced deck roles
    print("\nCQ7: Balanced deck roles")

    roles = [
        WinConditionCard,
        AirDefenceCard,
        GroundDefenceCard,
        TankAnswerCard,
        SwarmControlCard,
        DamagingSpellCard
    ]

    for role in roles:
        matching_cards = cards_of_type(deck1, role)

        print(role.name,card_names(matching_cards))

    # CQ8: Is the deck F2P?
    print("\nCQ8: Free-to-play deck")
    print(deck1 in F2PFriendlyDeck.instances())
    
    # 9 Which cards are most popular in expensive decks?
    print("\nCQ9: Popular cards in expensive decks")

    expensive_decks = ExpensiveDeck.instances()

    frequencies = Counter(card.name for deck in expensive_decks for card in deck.containsCard)

    for card, count in frequencies.most_common():
        print(card, count)
        
    # 10 Which decks are beatdown and F2P?
    print("\nCQ10: F2P beatdown decks")

    for deck in F2PBeatdownDeck.instances():
        print(deck.name)