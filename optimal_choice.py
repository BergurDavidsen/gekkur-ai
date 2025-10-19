import sys
from agent import Agent


def choose():
    if len(sys.argv) <= 2:
        print("Need to give current prize money and spins as arguments")
        return
    
    prize = int(sys.argv[1])
    spins = int(sys.argv[2])

    agent = Agent()
    q_table_name = "gekkur_values.json"

    agent.set_q_table(q_table_name)
    
    if (prize, spins) not in agent.q_table:
        print("that combination of price and spin is not possible")
        return
    
    result = agent.choice(prize, spins)

    if result:
        print("Spin again")
        return
    print("stop and take the money")

def optimal_choices():

    agent = Agent()
    q_table_name = "gekkur_values.json"

    agent.set_q_table(q_table_name)

    for item in agent.q_table:
        q_values = agent.q_table[item]
        q_max = max(q_values.values())
        best_actions = [a for a, q in q_values.items() if q == q_max][0]

        print(f"state: {item}, optimal action: {"spin again" if best_actions else "stop"}")
optimal_choices()