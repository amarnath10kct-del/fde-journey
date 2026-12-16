# Project — Number Guessing Game
import random
play = True 
while play:
    secret = random.randint(1,100)
    count = 0
    while True:
        try:
            number = int(input("Enter a Number: "))
            count += 1
            if number == secret:
                print(f"You are Correct , Number of attempt {count}")
                print("Do you want to play again? (yes/no)")
                value = input()
                if value == "yes":
                    play = True
                else:
                    play = False
                break
            elif number > secret:
                print("Too High")
            elif number < secret:
                print ("Too Low")
            if count == 7 :
                print("Game over, You Lost")
                print(f"The Secret Number is {secret}")
                print("Do you want to play again? (yes/no)")
                value = input()
                if value == "yes":
                    play = True
                else:
                    play = False
                break
            print(f"Attempts remaining:{7-count}")
            
        except ValueError :
            print("Please Enter a valid Number")
print("Thanks for playing!")

