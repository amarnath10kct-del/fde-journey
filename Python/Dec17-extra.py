import random
pick = ["Rock" , "Paper" , "Scissors"]
again = True
while again :
    rounds = 5
    player_score = 0
    computer_score =0
    while True:
        human = input("Enter your choice: ").strip().capitalize()
        if human not in pick :
            print("Enter the Correct Input")
            continue
        computer =  random.choice(pick)
        print(f"The Computer Choice :{computer}")
        rounds-=1
        if rounds == 0:
            print(f"Player Score is {player_score}")
            print(f"Computer Score is {computer_score}")   
            if player_score == computer_score:
                print ("Both have same score Game is Draw")
            elif player_score > computer_score:
                print ("Player wins the game")
            else:
                print ("Computer wins the game")
            print("Do you want to play again? (yes/no)")
            value = input().strip().capitalize()
            if value == "Yes":
                again = True
            else:
                again = False
            break
        if human == computer:
            print("Draw")
        elif human == "Rock" and computer =="Scissors":
            print("Player wins")
            player_score +=1
        elif human == "Rock" and computer =="Paper":
            print("Computer wins")
            computer_score +=1
        elif human == "Paper" and computer =="Rock":
            print("player wins")
            player_score +=1
        elif human == "Paper" and computer =="Scissors":
            print("computer wins")
            computer_score +=1
        elif human == "Scissors" and computer =="Paper":
            print("player wins")
            player_score +=1
        elif human == "Scissors" and computer =="Rock":
            print("computer wins ")
            computer_score +=1
print("Thanks for Playing !")



