# For future reference,
# When we create any files in coding, we always want to name it lowercase than uppercase.
# uppercase is mainly for other things like classes!
# It is better styling to use. I have changed your files this time, but just keep that in mind for future projects!
# Example: you had the name be Main.py, but now is main.py
import random

# Good note to keep in mind! When I changed the file name from Pokemon.py to pokemon.py,
# I had to change the import statement as well because it didn't match the file name anymore!
from pokemon import Bulbasaur, Charmander, Squirtle
# Same exact thing happened with Battle.py!
from battle import attackPokemon

def generatePokemon():
    r = random.randint(1,3)
    if r == 1:
        return Bulbasaur("Bulbasaur")
    elif r == 2:
        return Charmander("Charmander")
    else:
        return Squirtle("Squirtle")
    
def main():
    play = True
    while play:
        myTeam = [Bulbasaur("Bulby"), Charmander("Charchar"), Squirtle("Bubbles")]
        wildPokemon = generatePokemon()
        print(f"A wild {wildPokemon.species}")

        while True:
            response = input("Choose your Pokemon [Bulbasaur / Charmander / Squirtle: ")
            if response.lower() == "bulbasaur":
                myPokemon = myTeam[0]
                break
            elif response.lower() == "charmander":
                myPokemon = myTeam[1]
                break
            elif response.lower() == "squirtle":
                myPokemon = myTeam[2]
                break
            else:
                print("invalid choice")
            # Indentation error. It is going to continuously ask for a Pokemon choice instead of moving
            # onto the next part of the code.
        print(f"{myPokemon.name} has {myPokemon.health} HP")
        print(f"Wild {wildPokemon.name} has {wildPokemon.health} HP")

        while attackPokemon(myPokemon, wildPokemon):
            pass

        again = input("Do you want to play again? [yes/no]:")
        if again.lower() != "yes":
            play = False
        
        # Look at the indentation of the following line. Should be at the same level as the main function!

if __name__ == "__main__":
    main()

        

        