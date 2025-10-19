from abc import ABC, abstractmethod


class Player(ABC):

    @abstractmethod
    def choice(self, current_prize: int, round:int) -> bool:
        pass
