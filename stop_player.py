from player import Player
import random

class StopPlayer(Player):
    
    def choice(self, prize, round):
        
        if round == 1:
            return False
        return True