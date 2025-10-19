from agent import Agent

def print_optimal_choices(q_table_file="gekkur_values.json"):
    agent = Agent()
    agent.set_q_table(q_table_file)

    print("| Current Prize | Spin # | Optimal Action |")
    print("|---------------|--------|----------------|")

    for state, actions in sorted(agent.q_table.items()):
        prize, spin = state
        # Get the action with the max Q-value
        q_max = max(actions.values())
        best_action = [a for a, q in actions.items() if q == q_max][0]

        action_text = "Spin again" if best_action == 1 else "Stop"
        print(f"| {prize:,} | {spin} | {action_text} |")


print_optimal_choices()
