import random
from player import Player

class Game:

    MAX_PRIZE = 333_333
    MIN_PRIZE = 333_333
    def __init__(self):
        self.wheel = [20_000]*6*3 + [30_000]*2*3 + [40_000]*2*3 + [50_000]*3 + [self.MAX_PRIZE]*1 + [self.MIN_PRIZE]*2
        self.multiplier = 3
        self.current_prize = 0
        self.spins = 0
        

    def spin_wheel(self):

        result = random.choice(self.wheel)

        if result == self.MAX_PRIZE or result == self.MIN_PRIZE:
            return result
        
        result *= self.multiplier

        self.multiplier -= 1
        return result
                
    def play_game(self, player:Player):
        for i in range(3):
            self.spins += 1

            self.current_prize = self.spin_wheel()

            if self.current_prize == self.MAX_PRIZE or self.current_prize == self.MIN_PRIZE:
                return self.current_prize
            
            if self.spins == 3:
                return self.current_prize
            
            
            choice = player.choice(self.current_prize, self.spins)

            if not choice:
                return self.current_prize
            
        return self.current_prize
    
    def reset_game(self):
        self.current_prize = 0
        self.multiplier = 3
        self.spins = 0


