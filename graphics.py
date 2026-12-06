for wall in walls:
        box = tile_rect(wall).inflate(-1, -1)
        pygame.draw.rect(screen, "#526875", box)