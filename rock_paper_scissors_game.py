import random

round_num = 1
player_wins = 0
computer_wins = 0
options = ["rock", "paper", "scissors"]
WINS_NEEDED = 2

def get_result(computer_choice, player_choice):
    if computer_choice == player_choice:
        return "tie"
    if (computer_choice == "rock" and player_choice == "paper"
            or computer_choice == "scissors" and player_choice == "rock"
            or computer_choice == "paper" and player_choice == "scissors"):
        return "win"
    return "lose"


print("""--- Welcome to Rock, Paper, Scissors game! ---
1 = Rock.
2 = Paper.
3 = Scissors.""")

while True:
    computer_choice = random.choice(options)
    print(f"--- Round: {round_num} ---")
    choice = int(input("Choose an option (1, 2, 3): "))

    if not 1 <= choice <= 3:
         print("Invalid option! Choose 1, 2 or 3.")
         continue

    player_choice = choice - 1
    player_choice = options[player_choice]

    print(f"Computer chose: {computer_choice}")
    print(f"Player chose: {player_choice}")

    result = get_result(computer_choice=computer_choice, player_choice=player_choice)
    if result == "win":
        print("You Win!")
        player_wins += 1
    elif result == "lose":
        print("You Lose!")
        computer_wins += 1
    elif result == "tie":
        print("It's a Tie!")

    round_num += 1

    if player_wins == WINS_NEEDED or computer_wins == WINS_NEEDED:
        break

if computer_wins > player_wins:
    print(f"""
    --- You lost the game! ---
    
    Computer Wins: {computer_wins}
    
    Your Wins: {player_wins}""")
elif computer_wins < player_wins:
    print(f"""
    --- You Won! ---
    
    Computer Wins: {computer_wins}
    
    Your Wins: {player_wins}""")
else:
    print(f"""
    --- It's a Tie! ---
    Computer Score: {computer_wins}
    Your Score: {player_wins}""")