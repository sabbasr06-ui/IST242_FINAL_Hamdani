class Player:
    def __init__(self, start):
        self.position = start
        self.direction = (0, 0) # wait for the first key to press
        self.coins = 0

    def move(self):
        return 140 + self.coins * 35