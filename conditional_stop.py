from player import Player
import random

class ConditionalStop(Player):
    
    def choice(self, prize, round):
        
        if (prize<=60_000) and round == 1:
            return True
        return False