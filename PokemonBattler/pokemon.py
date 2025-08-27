import random
from move import Tackle, VineWhip, Scratch, Ember, WaterGun

class Pokemon:
    # You missed initalizing resistance, should be second to last in the parameters!
    def __init__(self,name,species,elements,moveSet, resistance, weakness):
        self.health = random.randint(115,150)
        self.attack = random.randint(80,115)
        self.speed = random.randint(80,115)
        self.defense = random.randint(80,115)
        
        # Need to initalize resistance here, also should be second to last!!
        self.name = name
        self.species = species
        self.moveSet = moveSet
        self.elements = elements
        self.resistance = resistance
        self.weakness = weakness
        

    def calculateDamage(self, move, attackerAttack, attackerName):
        import random
        if move.element in self.weakness:
            typeEffect = 2.0
            print(f"{attackerName} used {move.name}... it's super effective!")
        elif move.element in self.resistance:
            typeEffect = 0.5
            print(f"{attackerName} used {move.name}... it's not very effective.")
        else: 
            typeEffect = 1.0
            print(f"{attackerName} used {move.name}")
        base = ((0.44 *(attackerAttack / self.defense)) * move.basePower + 2)
        randMod = random.uniform(0.85, 1)
        crit = 2 if random.random() < 0.1 else 1
        modifier = move.STAB * typeEffect * crit * randMod
        damage = base * modifier
        self.health -= damage
        self.health = max(self.health, 0)


# For your code in particular, you are going to make moveSet a list of objects instead of strings.
# This is based on your parameters. Just to make it easier rather than to change your entire code to fit
# the main class structure for this. I changed bulbasaur to the correct format of your class. Change the rest
# on your own to have your Charmander and Squirtle to fit your classes standards.
class Bulbasaur(Pokemon):
    def __init__(self, name):
        super().__init__(name, "Bulbasaur", "Grass", [Tackle("Grass"), VineWhip("Grass")], 
            ["Water"], ["Fire"])  

class Charmander(Pokemon):
    def __init__(self, name):
        super().__init__(name, "Charmander", "Fire", [Scratch("Fire"),Ember("Fire")], 
            ["Water"],["Grass"])
                         
                         

class Squirtle(Pokemon):
    def __init__(self, name):
        super().__init__(name, "Squirtle", "Water", [Tackle("Water"),WaterGun("Water")], 
            ["Grass"], ["Fire"])
                         

                                        


