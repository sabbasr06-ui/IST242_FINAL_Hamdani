import pygame

from levels import COLS, ROWS, EXIT, COIN_COUNT

TILE = 34
WINDOW_SIZE = (COLS * TILE, ROWS * TILE + 56)


def tile_rect(position):
    x, y = position
    return pygame.Rect(x * TILE, y * TILE, TILE, TILE)

def draw_game(screen, font, player, walls, coins, enemies, won, lost):
    screen.fill("#192832")

    for wall in walls:
        box = tile_rect(wall).inflate(-1, -1)
        pygame.draw.rect(screen, "#526875", box)

    exit_box = tile_rect(EXIT)
    exit_color = "lightgreen" if not coins else "gray"
    pygame.draw.rect(screen, exit_color, exit_box.inflate(-2, -2), 2)
    label = font.render("EXIT", True, exit_color)
    screen.blit(label, label.get_rect(center=exit_box.center))

    for coin in coins:
        pygame.draw.circle(screen, "gold", tile_rect(coin).center, 8)

    # Draw the player.
    head = tile_rect(player.position).inflate(-8, -8)
    pygame.draw.rect(screen, "#74dfaa", head, border_radius=6)
    for eye_x in (head.left + 7, head.right - 7):
        pygame.draw.circle(screen, "#192832", (eye_x, head.top + 8), 2)