from player import Player
import random

class RandomPlayer(Player):
    
    def choice(self, prize, round):
        choice = random.random()
        if choice < 0.5:
            return True
        return False