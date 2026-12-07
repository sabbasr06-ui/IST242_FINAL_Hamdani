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

         # it will Open a few shortcuts so ghosts have alternate routes for flanking.
    shortcuts = []
    for x, y in walls:
        if not (0 < x < COLS - 1 and 0 < y < ROWS - 1):
            continue

        # Only remove a wall if it can connect with the two existing paths.
        if x % 2 == 0 and y % 2 == 1:
            shortcuts.append((x, y))
        elif x % 2 == 1 and y % 2 == 0:
            shortcuts.append((x, y))
