import random

def roll():
    return random.randint(1, 6)

# Get number of players
while True:
    players = input("Enter number of players (2-4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Must be between 2 and 4")
    else:
        print("Invalid, try again")

max_score = 50
players_score = [0 for _ in range(players)]

# Game loop
while True:
    for player_idx in range(players):
        print(f"\n🎲 Player {player_idx + 1}'s turn")
        current_score = 0

        while True:
            should_roll = input("Roll the dice? (y/n or q to quit): ").lower()

            if should_roll == "q":
                print("Game ended.")
                exit()

            if should_roll != "y":
                break

            value = roll()
            print("You rolled:", value)

            if value == 1:
                print("❌ You rolled a 1! Turn over.")
                current_score = 0
                break
            else:
                current_score += value
                print("Current turn score:", current_score)

        players_score[player_idx] += current_score
        print("Total score:", players_score[player_idx])

        # Check winner
        if players_score[player_idx] >= max_score:
            print(f"\n🏆 Player {player_idx + 1} wins!")
            print("Final scores:", players_score)
            exit()

    print("\n📊 Scores:", players_score)