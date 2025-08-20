# RPS
from random import choice

#set variables and constants
QUIT = "q"
CHOICES = ['rock', 'paper', 'scissors']
score = 0
did_win = False

def win(computer, point):
    print(f"You won! CPU picked {computer}.")
    point += 1
def lose(computer):
    print(f"You Lost! cpu picked {computer}.")
#################-------------- MAIN LOOP ---------------####################

while True:
    player = ""
    #Get random CPU selection
    cpu = choice(CHOICES) #too easy :(
    
    while player not in CHOICES:
        #Get player input
        player = input("Rock, paper, or scissors: ").lower
        #GRAMMER NAZI!
        if player in CHOICES:
            print("Learn to spell you fuck...")
        else:
            break


    #LOGIC!
    if player == cpu:
        print("It's a tie!")
    elif player == "scissors" and cpu == "rock":
        lose(cpu)
    elif player == "paper" and cpu == "scissors":
        lose(cpu)
    elif player == "rock" and cpu == "paper":
        lose(cpu)
    else:
        win(cpu, score)

    