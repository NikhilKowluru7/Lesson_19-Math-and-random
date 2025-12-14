import random
print("You are going to play rock, paper scissors!")
user = input("Enter your choice(rock, paper or  scissors)")
user = user.lower()
comp = random.choice(["rock","paper","scissors"])
print("You chose: ",user)
print("Computer chose: ",comp)
if user == comp:
    print("Its a tie!")
elif (user == "rock" and comp == "scissors") or (user == "paper" and comp =="rock") or (user == "scissors" and comp == "paper"):
    print("You win!")
else:
    print("Computer wins!")