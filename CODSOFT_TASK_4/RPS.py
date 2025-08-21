import random

choices = ["rock", "paper", "scissors"]

while True:
    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    try:
        user_input = int(input("Enter your choice (1/2/3): "))
        if user_input not in [1, 2, 3]:
            print("Invalid choice, please enter 1, 2, or 3.")
            continue
    except ValueError:
        print("Invalid input, please enter a number (1/2/3).")
        continue

    my_choice = choices[user_input - 1]
    comp_choice = random.choice(choices)

    print("You chose:", my_choice)
    print("Computer chose:", comp_choice)

    if my_choice == comp_choice:
        print("It's a draw!")
    elif (my_choice == "rock" and comp_choice == "scissors") or \
         (my_choice == "scissors" and comp_choice == "paper") or \
         (my_choice == "paper" and comp_choice == "rock"):
        print("You won!")
    else:
        print("Computer won!")

    play_again = input("Do you want to play again? (y/n): ").lower()
    if play_again != "y":
        print("Thanks for playing!")
        break
