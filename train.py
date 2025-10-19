import operator
import sys
from agent import Agent
from game import Game


def print_progress_bar(iteration, total, length=40):
    percent = iteration / total
    filled_length = int(length * percent)
    bar = '█' * filled_length + '-' * (length - filled_length)
    sys.stdout.write(f'\rProgress: |{bar}| {percent*100:.2f}% ({iteration}/{total})')
    sys.stdout.flush()
    
def train():
    training_games = 500_000
    
    steps = 100
    update_every = training_games//steps
    game = Game()
    player = Agent()
    q_table_file_name = "gekkur_values.json"
    #player.set_q_table(q_table_file_name)
    results = {}

    num_games = 500_000
    
    print(f"\n🎰 Simulating {training_games:,} games...\n")

    for i in range(training_games):
        result = game.play_game(player)
        results[result] = results.get(result, 0) + 1
        game.reset_game()

        player.update_q_values(result)

        player.epsilon = max(0.01, player.epsilon * player.epsilon_decay)
        if i % update_every == 0:
            print_progress_bar(i, training_games)

    print_progress_bar(training_games, training_games)
    print()  

    player.store_q_values(q_table_file_name)

    print(f"\n🎰 Simulating {num_games:,} games...\n")

    results = {}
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


train()