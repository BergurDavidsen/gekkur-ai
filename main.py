import operator
from agent import Agent
from conditional_stop import ConditionalStop
from game import Game
from random_player import RandomPlayer
from stop_player import StopPlayer

def print_results(results, player_name, total_games):
    print(f"\n### {player_name} Results")
    print("| Prize (kr) | Count | Percent |")
    print("|------------|-------|---------|")

    for prize, count in sorted(results.items(), key=operator.itemgetter(1), reverse=True):
        percent = (count / total_games) * 100
        print(f"| {prize:,} | {count:,} | {percent:.2f}% |")

    avg_prize = sum(prize * count for prize, count in results.items()) / total_games
    print(f"\n**Total games:** {total_games:,}  ")
    print(f"**Average prize:** {avg_prize:,.2f} kr  ")
    print("\n---")

def main():
    game = Game()
    
    # Initialize players
    players = {
        "ConditionalStop": ConditionalStop(),
        "StopPlayer": StopPlayer(),
        "RandomPlayer": RandomPlayer(),
        "Agent": Agent()
    }

    # Load Q-table for agent
    players["Agent"].set_q_table("gekkur_values.json")
    
    num_games = 500_000
    results = {name: {} for name in players}

    print(f"\n🎰 Simulating {num_games:,} games for each player...\n")

    for _ in range(num_games):
        for name, player in players.items():
            prize = game.play_game(player)
            results[name][prize] = results[name].get(prize, 0) + 1
            game.reset_game()

    # Print results for each player
    for name, res in results.items():
        print_results(res, name, num_games)

if __name__ == "__main__":
    main()
