Weapons ={
    # I might have a make dictionaries for each type of weapon like one for daggers and swords
    "Dagger":{"BaseDMG":5,"AtkSpeed":0.35,"Range":6,"Chance":"1 in 1"},
    "Falchion Knife":{"BaseDMG":5,"AtkSpeed":0.35,"Range":6,"Chance":"1 in 2"},
    "Gladius Dagger":{"BaseDMG":5,"AtkSpeed":0.32,"Range":6,"Chance":"1 in 4"},
    "Hook":{"BaseDMG":4.73,"AtkSpeed":0.39,"Range":6,"Chance":"1 in x"},
    # Straight swrods
    "Falchion Sword":{"BaseDMG":7.5,"AtkSpeed":0.59,"Range":8,"Chance":"1 in 1"},
    "Gladius Sword":{"BaseDMG":7.5,"AtkSpeed":0.5,"Range":8,"Chance":"1 in 2"},
    "Cutlass":{"BaseDMG":7.5,"AtkSpeed":0.59,"Range":8,"Chance":"1 in 2"},
    "Rapier":{"BaseDMG":7.5,"AtkSpeed":0.49,"Range":8,"Chance":"1 in 4"},
    "Chaos":{"BaseDMG":9.75,"AtkSpeed":0.59,"Range":8,"Chance":"1 in 16"},
    #Great swords
    "Crusader Sword":{"BaseDMG":12,"AtkSpeed":1,"Range":9,"Chance":"1 in 1"},
    "Long Sword":{"BaseDMG":12,"AtkSpeed":1.1,"Range":9,"Chance":"1 in 2"},
    #Gauntlet
    "Ironhand":{"BaseDMG":7.6,"AtkSpeed":0.5,"Range":6,"Chance":"1 in 1"},
    "Boxing Gloves":{"BaseDMG":8,"AtkSpeed":0.59,"Range":6,"Chance":"1 in 4"},
    "Relevator":{"BaseDMG":9.6,"AtkSpeed":0.69,"Range":6,"Chance":"1 in 4"},
    # Katanas
    "Uchigatana":{"BaseDMG":8.5,"AtkSpeed":0.6,"Range":9,"Chance":"1 in 1"},
    "Weapon":{"BaseDMG":8.925,"AtkSpeed":0.63,"Range":9,"Chance":"1 in 4"},
    #"Weapon":{"BaseDMG":x,"AtkSpeed":x,"Range":x,"Chance":"1 in x"},
    #Great axes
    "Double Battle Axe":{"BaseDMG":15.75,"AtkSpeed":1.05,"Range":9,"Chance":"1 in 1"},
    "Scythe":{"BaseDMG":14.25,"AtkSpeed":0.95,"Range":9,"Chance":"1 in x"},
    # Colossal Swords
    "Great Sword":{"BaseDMG":20,"AtkSpeed":1.2,"Range":10,"Chance":"1 in 1"},
    "Hammer":{"BaseDMG":22,"AtkSpeed":1.24,"Range":10,"Chance":"1 in 4"},
    "Skull Crusher":{"BaseDMG":24,"AtkSpeed":1.4,"Range":10,"Chance":"1 in 8"},
    "Dragon Slayer":{"BaseDMG":22,"AtkSpeed":1.2,"Range":10,"Chance":"1 in 16"},
    "Comically Large Spoon":{"BaseDMG":18,"AtkSpeed":1.2,"Range":10,"Chance":"1 in 16"}
}
if Weapons:
    print(f"Weapons: ",Weapons["Boxing Gloves"]["Range"])
    print(f"Damge:")