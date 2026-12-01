from pathlib import Path

from owlready2 import sync_reasoner

from . import data
from .base import onto


def main() -> None:
    with onto:
        sync_reasoner()

    ontology_path = Path(__file__).resolve().parents[2] / "clash.owl"
    onto.save(file=str(ontology_path), format="rdfxml")
