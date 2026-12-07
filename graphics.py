import pygame

from levels import COLS, ROWS, EXIT, COIN_COUNT

TILE = 34
WINDOW_SIZE = (COLS * TILE, ROWS * TILE + 56)


def tile_rect(position):
    x, y = position
    return pygame.Rect(x * TILE, y * TILE, TILE, TILE)