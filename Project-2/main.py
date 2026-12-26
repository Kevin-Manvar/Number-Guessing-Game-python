import random

Secret_number=random.randint(1,100)

attempts = 0
score = 100

print("\n___NUMBER GUSSING GAME___")
print("\nGuess a number 1 to 100")

while True:
    guess = int(input("Enter The Guess:"))

    attempts +=1

    if guess == Secret_number:
        print("CONGRRATULATION! YOU  GUESSED CORRECTLY! ")
        print(f"You Guessed The Correct Number In {attempts} Attempts!")


    elif guess < Secret_number:
        print("Too Low! Try Higher Number. ")

    else:
        print("Too High!, Try Lower Number. ")

    score-=10

    if score<0:
        score =0 

    else:
        ("Attempts:",attempts)
