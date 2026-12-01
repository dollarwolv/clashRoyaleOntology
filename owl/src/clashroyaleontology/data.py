from .base import onto
from .schema import *


def create_card(name, *categories, **attributes):
    card = Card(name, **attributes)
    card.is_a.extend(categories)
    return card


with onto:
    # ABox: one example deck using costs and rarities from the group catalogue.
    musketeer = create_card(
        "Musketeer",
        TroopCard,
        AirTargetingCard,
        SupportTroop,
        MediumSpellBaitCard,
        hasElixirCost=4,
        hasRarity="Rare",
    )

    arrows = create_card(
        "Arrows",
        SmallRemovalSpellCard,
        AirTargetingCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Common",
    )

    hog_rider = create_card(
        "HogRider", TroopCard, WinConditionCard, hasElixirCost=4, hasRarity="Rare"
    )

    cannon = create_card(
        "Cannon",
        BuildingCard,
        TankAnswerCard,
        hasElixirCost=3,
        hasRarity="Common",
    )

    skeletons = create_card("Skeletons", SwarmCard, hasElixirCost=1, hasRarity="Common")
    ice_spirit = create_card(
        "IceSpirit", TroopCard, hasElixirCost=1, hasRarity="Common"
    )
    ice_golem = create_card("IceGolem", TankCard, hasElixirCost=2, hasRarity="Rare")
    mini_pekka = create_card(
        "MiniPEKKA", TankCard, TankAnswerCard, hasElixirCost=4, hasRarity="Rare"
    )

    # Early cards from the 2016 soft launch, with costs and rarities from the catalogue.
    archers = create_card(
        "Archers",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        SupportTroop,
        TankAnswerCard,
        MediumSpellBaitCard,
        SiegeSupportCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Common",
    )
    baby_dragon = create_card(
        "BabyDragon",
        TankCard,
        FlyingCard,
        AirTargetingCard,
        GroundTargetingCard,
        SupportTroop,
        CounterPushTroop,
        SwarmControlCard,
        hasElixirCost=4,
        hasRarity="Epic",
    )
    balloon = create_card(
        "Balloon",
        TroopCard,
        FlyingCard,
        BuildingTargetingCard,
        WinConditionCard,
        hasElixirCost=5,
        hasRarity="Epic",
    )
    bomber = create_card(
        "Bomber",
        TroopCard,
        GroundTargetingCard,
        SupportTroop,
        TankAnswerCard,
        SwarmControlCard,
        hasElixirCost=2,
        hasRarity="Common",
    )
    fireball = create_card(
        "Fireball",
        MediumSpellCard,
        DamagingSpellCard,
        AirTargetingCard,
        GroundTargetingCard,
        SwarmControlCard,
        hasElixirCost=4,
        hasRarity="Rare",
    )
    giant = create_card(
        "Giant",
        BigTankCard,
        BuildingTargetingCard,
        WinConditionCard,
        hasElixirCost=5,
        hasRarity="Rare",
    )
    goblin_barrel = create_card(
        "GoblinBarrel",
        SpellCard,
        WinConditionCard,
        SmallSpellBaitCard,
        hasElixirCost=3,
        hasRarity="Epic",
    )
    goblins = create_card(
        "Goblins",
        SwarmCard,
        GroundTargetingCard,
        SmallSpellBaitCard,
        hasElixirCost=2,
        hasRarity="Common",
    )
    inferno_tower = create_card(
        "InfernoTower",
        BuildingCard,
        AirTargetingCard,
        GroundTargetingCard,
        TankAnswerCard,
        hasElixirCost=5,
        hasRarity="Rare",
    )
    knight = create_card(
        "Knight",
        TankCard,
        GroundTargetingCard,
        SupportTroop,
        CounterPushTroop,
        SiegeSupportCard,
        hasElixirCost=3,
        hasRarity="Common",
    )
    minions = create_card(
        "Minions",
        SwarmCard,
        FlyingCard,
        AirTargetingCard,
        GroundTargetingCard,
        TankAnswerCard,
        SmallSpellBaitCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Common",
    )
    mortar = create_card(
        "Mortar",
        SiegeBuildingCard,
        GroundTargetingCard,
        BuildingTargetingCard,
        WinConditionCard,
        SwarmControlCard,
        hasElixirCost=4,
        hasRarity="Common",
    )
    pekka = create_card(
        "PEKKA",
        BigTankCard,
        GroundTargetingCard,
        TankAnswerCard,
        CounterPushTroop,
        hasElixirCost=7,
        hasRarity="Epic",
    )
    prince = create_card(
        "Prince",
        TankCard,
        GroundTargetingCard,
        TankAnswerCard,
        CounterPushTroop,
        hasElixirCost=5,
        hasRarity="Epic",
    )
    rocket = create_card(
        "Rocket",
        BigSpellCard,
        DamagingSpellCard,
        AirTargetingCard,
        GroundTargetingCard,
        TankAnswerCard,
        hasElixirCost=6,
        hasRarity="Rare",
    )
    skeleton_army = create_card(
        "SkeletonArmy",
        SwarmCard,
        GroundTargetingCard,
        TankAnswerCard,
        SmallSpellBaitCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Epic",
    )
    spear_goblins = create_card(
        "SpearGoblins",
        SwarmCard,
        AirTargetingCard,
        GroundTargetingCard,
        SupportTroop,
        SmallSpellBaitCard,
        SwarmControlCard,
        hasElixirCost=2,
        hasRarity="Common",
    )
    tesla = create_card(
        "Tesla",
        BuildingCard,
        AirTargetingCard,
        GroundTargetingCard,
        SiegeSupportCard,
        hasElixirCost=4,
        hasRarity="Common",
    )
    valkyrie = create_card(
        "Valkyrie",
        TankCard,
        GroundTargetingCard,
        TankAnswerCard,
        SupportTroop,
        CounterPushTroop,
        SwarmControlCard,
        hasElixirCost=4,
        hasRarity="Rare",
    )
    witch = create_card(
        "Witch",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        TankAnswerCard,
        SupportTroop,
        MediumSpellBaitCard,
        SwarmControlCard,
        hasElixirCost=5,
        hasRarity="Epic",
    )
    x_bow = create_card(
        "XBow",
        SiegeBuildingCard,
        GroundTargetingCard,
        BuildingTargetingCard,
        WinConditionCard,
        SwarmControlCard,
        hasElixirCost=6,
        hasRarity="Epic",
    )
    zap = create_card(
        "Zap",
        SmallRemovalSpellCard,
        AirTargetingCard,
        GroundTargetingCard,
        SwarmControlCard,
        hasElixirCost=2,
        hasRarity="Common",
    )

    cards = [
        musketeer,
        arrows,
        hog_rider,
        cannon,
        skeletons,
        ice_spirit,
        ice_golem,
        mini_pekka,
    ]

    # OWL counts catalogue cards separately when they are declared distinct.
    AllDifferent(Card.instances())
    deck1 = Deck("MusketeerDeck", containsCard=cards)

    # OWL checks the average against 3.5. Python calculates it from the card costs.
    costs = [card.hasElixirCost for card in cards]
    deck1.hasAverageElixirCost = sum(costs) / len(costs)
