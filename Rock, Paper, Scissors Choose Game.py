import random

round_num = 1
player_score = 0
computer_score = 0
options = ["rock", "paper", "scissors"]

print("""--- Welcome to Rock, Paper, Scissors Choose game! ---
1 = Rock.
2 = Paper.
3 = Scissors.""")

while True:
    computer_choice = random.choice(options)
    print(f"--- Round: {round_num} ---")
    choice = int(input("Choose an option (1, 2, 3): "))
    
    if choice == 1:
        player_choice = options[0]
    elif choice == 2:
        player_choice = options[1]
    elif choice == 3:
        player_choice = options[2]
    else:
         print("Invalid option! Choose 1, 2 or 3.") 
         continue 
         
    print(f"Computer chose: {computer_choice}")
    print(f"Player chose: {player_choice}")
    
    if computer_choice == player_choice:
        print("Nobody won; Same answer!")
    elif computer_choice == options[0] and player_choice == options[1]:
        print("You win!")
        player_score += 1
    elif computer_choice == options[1] and player_choice == options[0]:
        print("You lost!")
        computer_score += 1
    elif computer_choice == options[2] and player_choice == options[0]:
        print("You win!")
        player_score += 1
    elif computer_choice == options[0] and player_choice == options[2]:
        print("You lost!")
        computer_score += 1
    elif computer_choice == options[1] and player_choice == options[2]:
        print("You win!")
        player_score += 1
    elif computer_choice == options[2] and player_choice == options[1]:
        print("You lost!")
        computer_score += 1
        
    round_num += 1
    
    if player_score == 2 or computer_score == 2:
        break
        
if computer_score > player_score:
    print(f"""
    --- You lost the game! ---
    
    Computer Score: {computer_score}
    
    Your Score: {player_score}""")
elif computer_score < player_score :
    print(f"""
    --- You Won! ---
    
    Computer Score: {computer_score}
    
    Your Score: {player_score}""")
else :
    print(f"""
    --- It's a Tie! ---
    
    Computer Score: {computer_score}
    
    Your Score: {player_score}""")
