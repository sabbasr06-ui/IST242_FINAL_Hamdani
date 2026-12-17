import random

# Keeps the numbers odd so there is room for walls between paths.
COLS = 17
ROWS = 13
COIN_COUNT = 5

START = (1, 1)
EXIT = (COLS - 2, ROWS - 2)
RED_START = (COLS - 2, 1)
PURPLE_START = (1, ROWS - 2)
COIN_COUNT = 5


def make_level():
    # it starts with a board made entirely of walls.
    walls = {(x, y) for y in range(ROWS) for x in range(COLS)}
    walls.remove(START)

    # it will Remember the route so that I can back up when I reach a dead end.
    route = [START]

    while route:
        x, y = route[-1]
        choices = []

        # it looks two tiles away. The tile between them will become a passage.
        for dx, dy in [(2, 0), (-2, 0), (0, 2), (0, -2)]:
            nx, ny = x + dx, y + dy

            inside_border = 0 < nx < COLS - 1 and 0 < ny < ROWS - 1
            if inside_border and (nx, ny) in walls:
                choices.append((nx, ny))

        if not choices:
            route.pop()  # Dead end: back up and try another direction.
            continue

        nx, ny = random.choice(choices)
        between = ((x + nx) // 2, (y + ny) // 2)

        walls.remove(between)
        walls.remove((nx, ny))
        route.append((nx, ny))

         # The interior walls are a separate pairs of already-open cells.
    shortcuts = [
        (x, y) for x, y in walls
        if 0 < x < COLS - 1 and 0 < y < ROWS - 1
        and x % 2 != y % 2
    ]
    walls.difference_update(random.sample(shortcuts, min(5, len(shortcuts))))
    #create extra escape routes around ghosts
    for cx, cy in [START, EXIT, RED_START, PURPLE_START]:
        for x in range(cx -1, cx +2):
            for y in range(cy -1, cy +2):
                if 0 < x < COLS - 1 and 0 < y < ROWS - 1:
                    walls.discard((x, y))

        # Do not put the coins under the player, a ghost, or the exit.
    reserved = {START, EXIT, RED_START, PURPLE_START}
    coin_spots = [
        (x, y)
        for y in range(1, ROWS - 1)
        for x in range(1, COLS - 1)
        if (x, y) not in walls and (x, y) not in reserved
    ]

    # generate different coin values
    coins = {}

    for position in random.sample(coin_spots, COIN_COUNT):
        coins[position] = random.choices([10,25,50], weights=[60, 30, 10])[0]
    return walls, coins
