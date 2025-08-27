import random

gameMax = 5
Play = True


while Play:
    ComputerNumber = random.randint(1,10)
    Win = False
    while gameMax > 0:
        print()
        playNumber= input("Enter a number 1-10:")
        playNumber = float(playNumber)
        if playNumber < 0 or playNumber > 10:
            print("Not within range")
            continue
        else:
            
            if playNumber > ComputerNumber:
                print("Number too big")
                gameMax -= 1
                print("You have", str(gameMax) + " tries left")
                if playNumber - ComputerNumber == 1:
                    print("1 number off")
            elif playNumber < ComputerNumber:
                print("Number too small")
                print("You have", str(gameMax) + " tries left")
                if ComputerNumber - playNumber == 1:
                    print("1 number off")
            else:
                Win = True
                print("You Win!")
        if Win:

            if(5 - gameMax) ==1:
                print("Congratulation! You won in ")
            else:
                print("Congratualtions! You won in", {5 - gameMax}, "tries")
        else:
            print("Out of tries! The correct number was", ComputerNumber)


        


