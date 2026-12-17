class Player:
    def __init__(self, start):
        self.position = start
        self.direction = (0, 0) # wait for the first key to press
        self.coins = 0
        self.score = 0

    def move_delay(self):
        return 140 + self.coins * 35


class Enemy:
    def __init__(self, start, can_flank=False):
        self.position = start
        self.can_flank = can_flank
        self.flank_steps = 0