from pathlib import Path

from owlready2 import sync_reasoner

from . import data
from .base import onto


def main() -> None:
    root_dir = Path(__file__).resolve().parents[2]

    # 1. Export raw facts to Turtle for Nemo BEFORE OWL reasoning
    ttl_path = root_dir / "clash.ttl"
    onto.world.as_rdflib_graph().serialize(destination=str(ttl_path), format="turtle")

    # 2. Run OWL reasoner and save inferred OWL ontology
    with onto:
        sync_reasoner()

    ontology_path = root_dir / "clash.owl"
    onto.save(file=str(ontology_path), format="rdfxml")
