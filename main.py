import pygame

from entities import Player, Enemy
from graphics import WINDOW_SIZE, draw_game
from levels import START, RED_START, PURPLE_START, make_level
from logic import move_player, move_enemy, caught_player, has_won

DIRECTIONS = {
    pygame.K_UP: (0, -1),     pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1),    pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0),   pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0),   pygame.K_d: (1, 0),
}

GHOST_DELAY = 420  # Increase this number to make the ghosts slower.