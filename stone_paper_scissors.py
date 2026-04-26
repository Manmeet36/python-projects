import random

CHOICES = {
    "1": "Stone",
    "2": "Paper",
    "3": "Scissors",
}
WIN_RULES = {
    ("Stone", "Scissors"): "Stone",
    ("Scissors", "Paper"): "Scissors",
    ("Paper", "Stone"): "Paper",
}


def get_computer_choice():
    return random.choice(list(CHOICES.values()))


def get_user_choice():
    print("\nChoose your move:")
    for key, name in CHOICES.items():
        print(f"  {key}. {name}")
    choice = input("Enter 1, 2 or 3: ").strip()
    return CHOICES.get(choice)


def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "Tie"
    winner = WIN_RULES.get((user_choice, computer_choice))
    if winner:
        return "User"
    return "Computer"


def print_round_result(user_choice, computer_choice, winner):
    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    if winner == "Tie":
        print("Result: It's a tie!")
    elif winner == "User":
        print("Result: You win!")
    else:
        print("Result: Computer wins!")


def show_menu():
    print("\nStone - Paper - Scissors")
    print("1. Play a round")
    print("2. Quit")


def main():
    print("Welcome to Stone - Paper - Scissors!")
    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            user_choice = get_user_choice()
            if not user_choice:
                print("Invalid selection. Please enter 1, 2 or 3.")
                continue
            computer_choice = get_computer_choice()
            winner = determine_winner(user_choice, computer_choice)
            print_round_result(user_choice, computer_choice, winner)
        elif choice == "2":
            print("Goodbye! Thanks for playing.")
            break
        else:
            print("Invalid menu option. Please choose 1 or 2.")


if __name__ == "__main__":
    main()
