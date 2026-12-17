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

def run_game(screen, clock, font):
    walls, coins = make_level()
    player = Player(START)
    enemies = [
        Enemy(RED_START),
        Enemy(PURPLE_START, can_flank=True),
    ]

    player_timer = 0
    ghost_timer = -3000
    next_direction = (0, 0)
    started = False
    won = False
    lost = False

    while True:
        elapsed = clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if event.key == pygame.K_r:
                    return True  # Tell main() to start a fresh round.
                if event.key in DIRECTIONS and not (won or lost):
                    next_direction = DIRECTIONS[event.key]
                    started = True
            
            if started and not (won or lost):
             player_timer += elapsed
            ghost_timer += elapsed

            if player_timer >= player.move_delay():
                player_timer = 0

                # get current player position
                x, y = player.position

                # gets its requested direction
                dx, dy = next_direction

                #check if the requeste is open
                if (x + dx, y + dy) not in walls:
                    player.direction = next_direction
                move_player(player, walls, coins)

                if has_won(player, coins):
                    won = True
                    player.direction = (0, 0)
                    print("You win! Press R to play again.")

                else:
                    lost = caught_player(player, enemies)
            if ghost_timer >= GHOST_DELAY and not (won or lost):
                ghost_timer = 0
                for enemy in enemies:
                    move_enemy(enemy, player, walls)
                    if enemy.position == player.position:
                        lost = True
                        break

        draw_game(screen, font, player, walls, coins, enemies, won, lost)


def main():
    pygame.init()
    screen = pygame.display.set_mode(WINDOW_SIZE)
    pygame.display.set_caption("Coin Maze")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 22)

    play_again = True
    while play_again:
        play_again = run_game(screen, clock, font)

    pygame.quit()


if __name__ == "__main__":
    main()

    
                