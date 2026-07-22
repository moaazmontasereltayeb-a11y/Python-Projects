import random

choices = ["rock", "paper", "scissors"]

print("===== Rock Paper Scissors =====")

while True:
    user = input("\nChoose (rock, paper, scissors) or 'exit': ").lower()

    if user == "exit":
        print("Goodbye!")
        break

    if user not in choices:
        print("Invalid choice!")
        continue

    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("It's a Draw!")
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        print("You Win!")
    else:
        print("You Lose!")