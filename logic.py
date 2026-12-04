import random
from collection import deque

from levels import EXIT


def next_position(position, direction):
    x, y = position
    dx, dy = direction
    return x + dx, y + dy