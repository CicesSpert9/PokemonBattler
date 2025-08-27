def attackPokemon(myPokemon, wildPokemon):
    prompt = True
    while prompt:
        move1 = myPokemon.moveSet[0].name
        move2 = myPokemon.moveSet[1].name
        # What looks wrong with this? Why would we use an input f...? Something is missing!
        response = input(f"{move1} or {move2} ")
        if response == move1:
            # Capitalization/naming convention issues here... Find out what i'm talking about :)
            myMove = myPokemon.moveSet[0]
            prompt = False
        elif response == move2:
            myMove = myPokemon.moveSet[1]
            prompt = False
        else: 
            print("invalid prompt.")

    if myPokemon.speed >= wildPokemon.speed:
        wildPokemon.calculateDamage(myMove, myPokemon.attack, myPokemon.name)
        if wildPokemon.health > 0:
            myPokemon.calculateDamage(wildPokemon.moveSet[1], wildPokemon.attack, wildPokemon.name)
    else:
        myPokemon.calculateDamage(wildPokemon.moveSet[1], wildPokemon.attack, wildPokemon.name)
        if myPokemon.health > 0:
            wildPokemon.calculateDamage(myMove, myPokemon.attack, myPokemon.name)

    # This line prints out the object myPokemon rather than the name.
    print(f"{myPokemon.name} has {myPokemon.health:.2f} HP left.")
    print(f"Wild {wildPokemon.name} has {wildPokemon.health:.2f} HP left")

    # The pokemon's health is never going to be less than 0. So we can set it to ==.
    if wildPokemon.health == 0:
        print("The wild Pokemon has been defeated.")
        return False
    # What are you comparing here?
    elif myPokemon.health == 0:
        print("Your Pokemon has been defeated.")
    else:
        return True



    