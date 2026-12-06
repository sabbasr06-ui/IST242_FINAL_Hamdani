import random

# Keeps the numbers odd so there is room for walls between paths.
COLS = 17
ROWS = 13

START = (1, 1)
EXIT = (COLS - 2, ROWS - 2)
COIN_COUNT = 5


def make_level():
    # it starts with a board made entirely of walls.
    walls = {(x, y) for y in range(ROWS) for x in range(COLS)}
    walls.remove(START)

    # Remembers the route so I can back up when I reach a dead end.
    route = [START]