import random
from collection import deque

from levels import EXIT


def next_position(position, direction):
    x, y = position
    dx, dy = direction
    return x + dx, y + dy

def move_player(player, walls, coins):
    """Move one tile, stop at walls, and pick up coins."""
    target = next_position(player.position, player.direction)

    if target in walls:
        player.direction = (0, 0)
        return

    player.position = target

    if target in coins:
        coins.remove(target)
        player.coins += 1