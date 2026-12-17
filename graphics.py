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
    exit_color = "lightgreen" 
    pygame.draw.rect(screen, exit_color, exit_box.inflate(-2, -2), 2)
    label = font.render("EXIT", True, exit_color)
    screen.blit(label, label.get_rect(center=exit_box.center))

   # different coin colors
    coin_colors = {10: "gold", 25: "silver", 50: "orange"}
    for position, value in coins.items():
       pygame.draw.circle(screen, coin_colors[value], tile_rect(position).center, 9)

    # Draw the player.
    head = tile_rect(player.position).inflate(-8, -8)
    pygame.draw.rect(screen, "#74dfaa", head, border_radius=6)
    for eye_x in (head.left + 7, head.right - 7):
        pygame.draw.circle(screen, "#192832", (eye_x, head.top + 8), 2)

        # Draw the ghosts.
    for enemy in enemies:
        if enemy.flank_steps > 0:
            color = "hotpink"
        elif enemy.can_flank:
            color = "mediumpurple"
        else:
            color = "tomato"

        body = tile_rect(enemy.position).inflate(-6, -6)
        pygame.draw.rect(screen, color, body, border_radius=9)

        for eye_x in (body.left + 8, body.right - 8):
            eye = (eye_x, body.top + 10)
            pygame.draw.circle(screen, "white", eye, 4)
            pygame.draw.circle(screen, "black", eye, 2)

            if lost:
             message = "A ghost caught you! Press R for a new maze."
            elif won:
             message = f"You win! Score: {player.coins * 10}.| Press R to play again with a new maze."
            else:
             message = f"Score: {player.coins * 10}. | Collect coins or reach the exit to win!"
    else:
        message = f"Coins: {player.coins}/{COIN_COUNT}  |  Collect all coins to open the exit."

    board_bottom = ROWS * TILE
    screen.blit(font.render(message, True, "white"), (10, board_bottom + 5))
    controls = "Arrows / WASD: steer      R: new maze      Esc: quit"
    screen.blit(font.render(controls, True, "lightgray"), (10, board_bottom + 29))
    pygame.display.flip()