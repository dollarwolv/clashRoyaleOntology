from pathlib import Path
from owlready2 import sync_reasoner, Nothing, OwlReadyInconsistentOntologyError
from time import perf_counter
from .schema import Card, Deck
from . import data
from .base import onto
from .CQs import competency_questions

def main() -> None:
    root_dir = Path(__file__).resolve().parents[2]
    
    cards = list(Card.instances())
    decks = list(Deck.instances())

    #check if we have 50 cards
    assert len(cards) == 50

    #making sure each card has elixir and rarity
    for card in cards:
        assert card.hasElixirCost is not None
        assert card.hasRarity is not None

    #make sure each deck has 8 card that are unique
    for deck in decks:
        assert len(deck.containsCard) == 8
        assert len(set(deck.containsCard)) == 8

        expected_average = sum(
            card.hasElixirCost for card in deck.containsCard
        ) / 8

        assert deck.hasAverageElixirCost == expected_average

    print("ABox validation passed")

    # 1. Export raw facts to Turtle for Nemo BEFORE OWL reasoning
    ttl_path = root_dir / "clash.ttl"
    onto.world.as_rdflib_graph().serialize(destination=str(ttl_path), format="turtle")

    # 2. Run OWL reasoner and save inferred OWL ontology
    start = perf_counter()

    try:
        with onto:
            sync_reasoner()

    except OwlReadyInconsistentOntologyError:
        print("Ontology consistent: False")
        raise

    elapsed = perf_counter() - start

    print("Ontology consistent: True")
    print(f"Reasoning time: {elapsed:.3f} seconds")
    print("\nOntology stats")

    print("Classes:", len(list(onto.classes())))
    print("Object properties:", len(list(onto.object_properties())))
    print("Data properties:", len(list(onto.data_properties())))
    print("Individuals:", len(list(onto.individuals())))
    print("Cards:", len(cards))
    print("Decks:", len(decks))
    
    print("\nDecks")

    for deck in decks:
        print(f"\n{deck.name}:")

        for cls in Deck.descendants():
            if cls != Nothing and deck in cls.instances():
                print(f" - {cls.name}")
                
    competency_questions()

    ontology_path = root_dir / "clash.owl"
    onto.save(file=str(ontology_path), format="rdfxml")
