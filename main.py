import operator
from agent import Agent
from conditional_stop import ConditionalStop
from game import Game
from random_player import RandomPlayer
from stop_player import StopPlayer

def main():
    game = Game()
    #player = ConditionalStop()
    player = Agent()
    player.set_q_table("gekkur_values.json")
    
    results = {}
    num_games = 10_000_000

    print(f"\n🎰 Simulating {num_games:,} games...\n")

    for i in range(num_games):
        result = game.play_game(player)
        results[result] = results.get(result, 0) + 1
        game.reset_game()

    # Sort results by frequency (descending)
    results = dict(sorted(results.items(), key=operator.itemgetter(1), reverse=True))

    total_games = sum(results.values())
    avg_prize = sum(prize * count for prize, count in results.items()) / total_games

    # --- Nicely formatted output ---
    print("═══════════════════════════════════════════════")
    print(f"{'Prize (kr)':>12} | {'Count':>10} | {'Percent':>8}")
    print("───────────────────────────────────────────────")

    for prize, count in results.items():
        percent = (count / total_games) * 100
        print(f"{prize:>12,} | {count:>10,} | {percent:>7.2f}%")

    print("═══════════════════════════════════════════════")
    print(f"Total games: {total_games:,}")
    print(f"Average prize: {avg_prize:,.2f} kr")
    print("═══════════════════════════════════════════════\n")


if __name__ == "__main__":
    main()
