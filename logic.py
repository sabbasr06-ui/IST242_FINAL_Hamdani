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


def has_won(player, coins):
    """The exit only works after all coins are collected."""
    return player.position == EXIT and not coins

def caught_player(player, enemies):
    """Check whether any ghost is on the player's tile."""
    return any(enemy.position == player.position for enemy in enemies)

def first_step_toward(start, target, walls, avoid=None):
    """Find the first step on a shortest path through the maze."""
    if start == target:
        return start

    # it will Explore nearby tiles first. Each tile remembers the first
    # step so the ghost would be able to take it to reach it.
    queue = deque([start])
    first_step = {start: start}

    while queue:
        tile = queue.popleft()

        for direction in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            neighbor = next_position(tile, direction)

            if neighbor in walls or neighbor in first_step or neighbor == avoid:
                continue

            if tile == start:
                first_step[neighbor] = neighbor
            else:
                first_step[neighbor] = first_step[tile]

            if neighbor == target:
                return first_step[neighbor]

            queue.append(neighbor)

    return start  # No open route, so stay put.