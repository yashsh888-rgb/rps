import random
choices = ["stone" , "paper" , "scissor"]
while True:
    user = input ("enter your move ")

    computer = random.choice(choices)

    print("computer turn" , computer)

    if user == computer:
        print("oh no its a tie")

    elif user == "stone" and computer == "scissor":
        print ("you win ") 

    elif user == "paper" and computer == "stone":
        print ("you win ") 

    elif user == "scissor" and computer == "paper":
        print ("you win ") 

    elif user in choices:
        print("computer wins")
        
    else:
        print("invalid")