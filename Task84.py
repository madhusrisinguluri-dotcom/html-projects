secret=7
guess=0
while guess!=secret:
    guess=int(input("Guess Number:"))
    if guess< secret:
        print("Too Low")
    elif guess > secret:
        print("Too High")
    else:
        print("Correct! you guessed it")        