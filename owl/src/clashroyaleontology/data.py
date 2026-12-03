from .base import onto
from .schema import *


def create_card(name, *categories, **attributes):
    card = Card(name, **attributes)
    card.is_a.extend(categories)
    return card

def create_deck(name, cards):
    deck = Deck(name, containsCard=cards)
    
    costs = [card.hasElixirCost for card in cards]
    deck.hasAverageElixirCost = sum(costs) / len(costs)
    return deck

with onto:
    musketeer = create_card(
        "Musketeer",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        SupportTroop,
        MediumSpellBaitCard,
        hasElixirCost=4,
        hasRarity="Rare",
    )

    arrows = create_card(
        "Arrows",
        SmallRemovalSpellCard,
        AirTargetingCard,
        GroundTargetingCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Common",
    )

    hog_rider = create_card(
        "HogRider",
        TroopCard,
        WinConditionCard,
        BuildingTargetingCard,
        MeleeAttackCard,
        hasElixirCost=4,
        hasRarity="Rare",
    )

    cannon = create_card(
        "Cannon",
        BuildingCard,
        GroundTargetingCard,
        RangedAttackCard,
        TankAnswerCard,
        hasElixirCost=3,
        hasRarity="Common",
    )

    skeletons = create_card(
        "Skeletons",
        SwarmCard,
        GroundTargetingCard,
        MeleeAttackCard,
        hasElixirCost=1,
        hasRarity="Common",
    )

    ice_spirit = create_card(
        "IceSpirit",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        SupportTroop,
        hasElixirCost=1,
        hasRarity="Common",
    )

    ice_golem = create_card(
        "IceGolem",
        TankCard,
        BuildingTargetingCard,
        MeleeAttackCard,
        SupportTroop,
        hasElixirCost=2,
        hasRarity="Rare",
    )

    mini_pekka = create_card(
        "MiniPEKKA",
        TankCard,
        GroundTargetingCard,
        MeleeAttackCard,
        TankAnswerCard,
        CounterPushTroop,
        hasElixirCost=4,
        hasRarity="Rare",
    )


    archers = create_card(
        "Archers",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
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
        RangedAttackCard,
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
        MeleeAttackCard,
        WinConditionCard,
        hasElixirCost=5,
        hasRarity="Epic",
    )

    bomber = create_card(
        "Bomber",
        TroopCard,
        GroundTargetingCard,
        RangedAttackCard,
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
        MeleeAttackCard,
        WinConditionCard,
        hasElixirCost=5,
        hasRarity="Rare",
    )

    goblin_barrel = create_card(
        "GoblinBarrel",
        SpellCard,
        GroundTargetingCard,
        WinConditionCard,
        SmallSpellBaitCard,
        hasElixirCost=3,
        hasRarity="Epic",
    )

    goblins = create_card(
        "Goblins",
        SwarmCard,
        GroundTargetingCard,
        MeleeAttackCard,
        SmallSpellBaitCard,
        hasElixirCost=2,
        hasRarity="Common",
    )

    inferno_tower = create_card(
        "InfernoTower",
        BuildingCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        TankAnswerCard,
        hasElixirCost=5,
        hasRarity="Rare",
    )

    knight = create_card(
        "Knight",
        TankCard,
        GroundTargetingCard,
        MeleeAttackCard,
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
        RangedAttackCard,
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
        RangedAttackCard,
        WinConditionCard,
        SwarmControlCard,
        hasElixirCost=4,
        hasRarity="Common",
    )

    pekka = create_card(
        "PEKKA",
        BigTankCard,
        GroundTargetingCard,
        MeleeAttackCard,
        TankAnswerCard,
        CounterPushTroop,
        hasElixirCost=7,
        hasRarity="Epic",
    )

    prince = create_card(
        "Prince",
        TankCard,
        GroundTargetingCard,
        MeleeAttackCard,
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
        MeleeAttackCard,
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
        RangedAttackCard,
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
        RangedAttackCard,
        SiegeSupportCard,
        hasElixirCost=4,
        hasRarity="Common",
    )

    valkyrie = create_card(
        "Valkyrie",
        TankCard,
        GroundTargetingCard,
        MeleeAttackCard,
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
        RangedAttackCard,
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
        RangedAttackCard,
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


    the_log = create_card(
        "TheLog",
        SmallRemovalSpellCard,
        GroundTargetingCard,
        SwarmControlCard,
        SiegeSupportCard,
        hasElixirCost=2,
        hasRarity="Legendary",
    )

    goblin_gang = create_card(
        "GoblinGang",
        SwarmCard,
        AirTargetingCard,
        GroundTargetingCard,
        MeleeAttackCard,
        RangedAttackCard,
        TankAnswerCard,
        SmallSpellBaitCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Common",
    )

    dart_goblin = create_card(
        "DartGoblin",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        SmallSpellBaitCard,
        SupportTroop,
        SiegeSupportCard,
        hasElixirCost=3,
        hasRarity="Rare",
    )

    bats = create_card(
        "Bats",
        SwarmCard,
        FlyingCard,
        AirTargetingCard,
        GroundTargetingCard,
        MeleeAttackCard,
        TankAnswerCard,
        SmallSpellBaitCard,
        SwarmControlCard,
        SupportTroop,
        hasElixirCost=2,
        hasRarity="Common",
    )

    firecracker = create_card(
        "Firecracker",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        TankAnswerCard,
        MediumSpellBaitCard,
        SwarmControlCard,
        SupportTroop,
        SiegeSupportCard,
        hasElixirCost=3,
        hasRarity="Common",
    )

    barbarian_barrel = create_card(
        "BarbarianBarrel",
        SmallRemovalSpellCard,
        GroundTargetingCard,
        SwarmControlCard,
        hasElixirCost=2,
        hasRarity="Epic",
    )

    princess = create_card(
        "Princess",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        SmallSpellBaitCard,
        MediumSpellBaitCard,
        SwarmControlCard,
        SupportTroop,
        hasElixirCost=3,
        hasRarity="Legendary",
    )

    electro_wizard = create_card(
        "ElectroWizard",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        TankAnswerCard,
        MediumSpellBaitCard,
        SupportTroop,
        CounterPushTroop,
        SiegeSupportCard,
        hasElixirCost=4,
        hasRarity="Legendary",
    )

    elixir_golem = create_card(
        "ElixirGolem",
        BigTankCard,
        BuildingTargetingCard,
        MeleeAttackCard,
        WinConditionCard,
        hasElixirCost=3,
        hasRarity="Rare",
    )

    ronin = create_card(
        "Ronin",
        TankCard,
        GroundTargetingCard,
        MeleeAttackCard,
        SupportTroop,
        CounterPushTroop,
        hasElixirCost=5,
        hasRarity="Legendary",
    )

    electro_spirit = create_card(
        "ElectroSpirit",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        SupportTroop,
        hasElixirCost=1,
        hasRarity="Common",
    )

    golden_knight = create_card(
        "GoldenKnight",
        TankCard,
        GroundTargetingCard,
        MeleeAttackCard,
        SwarmControlCard,
        SupportTroop,
        CounterPushTroop,
        hasElixirCost=4,
        hasRarity="Champion",
    )

    mega_knight = create_card(
        "MegaKnight",
        BigTankCard,
        GroundTargetingCard,
        MeleeAttackCard,
        SwarmControlCard,
        CounterPushTroop,
        hasElixirCost=7,
        hasRarity="Legendary",
    )

    poison = create_card(
        "Poison",
        MediumSpellCard,
        DamagingSpellCard,
        AirTargetingCard,
        GroundTargetingCard,
        SwarmControlCard,
        hasElixirCost=4,
        hasRarity="Epic",
    )

    rage = create_card(
        "Rage",
        SmallSpellCard,
        DamagingSpellCard,
        AirTargetingCard,
        GroundTargetingCard,
        SwarmControlCard,
        hasElixirCost=2,
        hasRarity="Epic",
    )

    skeleton_barrel = create_card(
        "SkeletonBarrel",
        SwarmCard,
        FlyingCard,
        BuildingTargetingCard,
        WinConditionCard,
        SmallSpellBaitCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Common",
    )

    guards = create_card(
        "Guards",
        SwarmCard,
        GroundTargetingCard,
        MeleeAttackCard,
        TankAnswerCard,
        SmallSpellBaitCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Epic",
    )

    tornado = create_card(
        "Tornado",
        MediumSpellCard,
        DamagingSpellCard,
        AirTargetingCard,
        GroundTargetingCard,
        SwarmControlCard,
        hasElixirCost=3,
        hasRarity="Epic",
    )

    wizard = create_card(
        "Wizard",
        TroopCard,
        AirTargetingCard,
        GroundTargetingCard,
        RangedAttackCard,
        TankAnswerCard,
        MediumSpellBaitCard,
        SwarmControlCard,
        SupportTroop,
        CounterPushTroop,
        hasElixirCost=5,
        hasRarity="Rare",
    )

    bandit = create_card(
        "Bandit",
        TroopCard,
        GroundTargetingCard,
        MeleeAttackCard,
        CounterPushTroop,
        hasElixirCost=3,
        hasRarity="Legendary",
    )


    AllDifferent(Card.instances())
    
    

    deck1 = create_deck("MusketeerDeck", [
        musketeer,
        arrows,
        hog_rider,
        cannon,
        skeletons,
        ice_spirit,
        ice_golem,
        mini_pekka
    ])

    deck2 = create_deck("GiantBeatdownDeck", [
        giant,
        musketeer,
        archers,
        baby_dragon,
        fireball,
        cannon,
        skeletons,
        mini_pekka
    ])
    
    deck3 = create_deck("ExpensiveBeatdownDeck", [
        giant,
        pekka,
        rocket,
        prince,
        witch,
        baby_dragon,
        fireball,
        archers
    ])
    
    deck4 = create_deck("LogBaitDeck", [
        goblin_barrel,
        princess,
        goblin_gang,
        knight,
        inferno_tower,
        rocket,
        the_log,
        ice_spirit
    ])
    
    deck5 = create_deck("MediumSpellBaitExample", [
        hog_rider,
        musketeer,
        archers,
        firecracker,
        fireball,
        cannon,
        skeletons,
        ice_spirit
    ])
    
    deck6 = create_deck("XBowSiegeDeck", [
        x_bow,
        tesla,
        archers,
        knight,
        fireball,
        the_log,
        skeletons,
        ice_spirit
    ])
    
    deck7 = create_deck("CounterPushExample", [
        pekka,
        bandit,
        electro_wizard,
        hog_rider,
        poison,
        zap,
        mega_knight,
        bats
    ])
    
    deck8 = create_deck("ModifiedMusketeerDeck", [
        musketeer,
        arrows,
        giant,
        cannon,
        skeletons,
        ice_spirit,
        ice_golem,
        mini_pekka
    ])
    # Calculate the average elixir cost externally.
    costs = [card.hasElixirCost for card in cards]
    deck1.hasAverageElixirCost = sum(costs) / len(costs)