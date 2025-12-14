import random 
print("I will generate a number between 1 to 10, try and guess my number!")
compnum = random.randint(1,10)
while True:
    guess = int(input("Enter your guess: "))
    if guess == compnum:
        print("You have guessed it correctly!")
        break
    else:
        print("Try again!")