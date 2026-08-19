import pygame


def main():
    pygame.init()

    screen_width, screen_height = 500, 400
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Mini Sprite Adventure")

    x, y = 50, 50
    sprite_width, sprite_height = 60, 60
    speed = 4

    CHARCOAL = (24, 24, 28)
    CYBER_PINK = (255, 0, 127)
    CYAN = (0, 240, 255)
    NEON_GREEN = (57, 255, 20)
    ORANGE = (255, 110, 0)
    GOLD = (255, 215, 0)
    PURPLE = (128, 0, 255)

    current_color = CYBER_PINK

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pressed = pygame.key.get_pressed()

        if pressed[pygame.K_LEFT]:
            x -= speed
        if pressed[pygame.K_RIGHT]:
            x += speed
        if pressed[pygame.K_UP]:
            y -= speed
        if pressed[pygame.K_DOWN]:
            y += speed

        x = min(max(0, x), screen_width - sprite_width)
        y = min(max(0, y), screen_height - sprite_height)

        if x == 0:
            current_color = CYAN
        elif x == screen_width - sprite_width:
            current_color = GOLD
        elif y == 0:
            current_color = ORANGE
        elif y == screen_height - sprite_height:
            current_color = NEON_GREEN
        else:
            current_color = CYBER_PINK

        screen.fill(CHARCOAL)

        pygame.draw.circle(screen, NEON_GREEN, (420, 320), 35)
        pygame.draw.circle(screen, PURPLE, (80, 320), 35, 4)

        sprite_rect = pygame.Rect(x, y, sprite_width, sprite_height)
        pygame.draw.rect(screen, current_color, sprite_rect)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()