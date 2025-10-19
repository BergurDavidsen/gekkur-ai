import json
from player import Player
import numpy as np

class Agent(Player):
    
    def __init__(self):
        self.q_table = dict()
        self.episodes = []
        self.epsilon = 0.5
        self.epsilon_decay = 0.99999

    def set_q_table(self, json_file:str):   
        with open (json_file, "r") as file: 
            data = json.load(file)
        self.q_table = {tuple(json.loads(k)): v for k, v in data.items()}            

        self.q_table = {
        tuple(json.loads(state)): {int(a): q for a, q in actions.items()}
        for state, actions in data.items()
        }

        self.epsilon = 0
        
    def store_q_values(self, file_name:str):
        serializable_q_table = {json.dumps(k): v for k, v in self.q_table.items()}
        with open(file_name, "w") as file:
            json.dump(serializable_q_table, file, indent=2)

    def update_q_values(self, reward:int):
        alpha = 0.1
        gamma = 0.9

        for i, (s, a) in enumerate(self.episodes):
            if i < len(self.episodes) - 1:
                s_next, _ = self.episodes[i+1]
                max_future_Q = max(self.q_table[s_next].values())
            else:
                max_future_Q = 0
            old_value = self.q_table[s][a]
            target = reward + gamma * max_future_Q
            self.q_table[s][a] = old_value + alpha * (target - old_value)

        self.episodes = []

    def choice(self, prize, round):
        actions = [0, 1]

        state = (prize, round)

        if state not in self.q_table:
            self.q_table[state] = {a:0.0 for a in actions}
        
        if np.random.rand() < self.epsilon:
            action = np.random.choice(actions)
        
        else:
            q_values = self.q_table[state]
            q_max = max(q_values.values())
            best_actions = [a for a, q in q_values.items() if q == q_max]
            action = np.random.choice(best_actions)

        self.episodes.append((state, action))
        return action