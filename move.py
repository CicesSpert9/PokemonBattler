class move:
    def __init__(self, basePower, element, name, pokeType):
        self.basePower = basePower
        self.element = element
        self.name = name
        self.STAB = 1.5 if self.element == pokeType else 1.0

class Tackle(move):
    def __init__(self,pokeType):
        super().__init__(50,"Normal","Tackle", pokeType )

class Scratch(move):
    def __init__(self,pokeType):
        super().__init__(40,"Normal","Scratch", pokeType )

class VineWhip(move):
    def __init__(self,pokeType):
        super().__init__(45,"Grass","VineWhip", pokeType )

class Ember(move):
    def __init__(self,pokeType):
        super().__init__(40,"Fire","Ember", pokeType )

class WaterGun(move):
    def __init__(self,pokeType):
        super().__init__(40,"Water","WaterGun", pokeType )