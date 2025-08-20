# guess the number with a Higher or lower hint!
import random
ANSWER = random.randint(1, 100)
guess = ''

def equality_Check(g, A):
    if g < A:
        return "Higher"
    else:
        return "Lower"
    

while True:
    next_guess = int(input(f"Guess a number from 1 - 100. Previous guess, {guess}: "))
    int(next_guess)
    guess = next_guess
    if guess != ANSWER:
        result = equality_Check(guess, ANSWER)
        print(result)
    else:
        break

print("You got it!")
