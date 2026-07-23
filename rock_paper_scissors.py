import random

choices = ["rock", "paper", "scissors"]

print("===== ROCK PAPER SCISSORS =====")

while True:
    user = input("\nEnter rock, paper or scissors: ").lower()

    if user not in choices:
        print("Invalid choice!")
        continue

    computer = random.choice(choices)

    print("You chose:", user)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a Tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You Win!")
    else:
        print("Computer Wins!")

    again = input("Play again? (yes/no): ").lower()

    if again != "yes":
        print("Thank you for playing!")
        break
