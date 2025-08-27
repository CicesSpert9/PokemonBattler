import random

gameMax = 5
Play = True

while Play:
    ComputerNumber = random.randint(1, 10)
    Win = False
    while gameMax > 0:
        print()
        playNumber = input("Enter a number 1-10: ")
        playNumber = float(playNumber)
        if playNumber < 1 or playNumber > 10:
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
                gameMax -= 1
                print("You have", str(gameMax) + " tries left")
            else:
                Win = True
                print("You Win!")
                if (5 - gameMax) == 1:
                    print("Congratulations! You won in 1 try.")
                else:
                    print("Congratulations! You won in", 5 - gameMax, "tries.")
                break
        if Win:
            break

    if not Win:
        print("Out of tries! The correct number was", ComputerNumber)
    Play = input("Do you want to play again? (yes/no): ").lower() == "yes"
    gameMax = 5