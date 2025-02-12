# RPS
from random import choice

#set variables and constants
QUIT = "q"
CHOICES = ['rock', 'paper', 'scissors']


while True:
    player = " "
    #Get random CPU selection
    cpu = choice(CHOICES) #too easy :(
    
    #Get player input
    player = input("Rock, paper, or scissors").lower
    #GRAMMER NAZI!
    if player not in CHOICES:
        print("Learn to spell you fuck...")
        exit

    #LOGIC!
    if player == cpu:
        print("It's a tie!")
    #display winner and update scores.


    def score(computer, point):
        print(f"You lost! CPU picked{computer}")
        point += 1