
# Importing and Initialization
import pygame

def main():
    pygame.init()

    # Screen Basics
    screen_width, screen_height = 1000, 800
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Mini Sprite Adventure")

    # Sprite Basics
    x, y = 100, 100
    sprite_width, sprite_height = 120, 120
    speed = 4

    # Define Colour Variables
    white = (225, 225, 225)
    black = (0, 0, 0)
    red = (225, 0, 0)
    green = (0, 225, 0)
    blue = (0, 0, 225)
    purple = (150, 0, 175)
    current_colour = white

    # Clock and Main Game Loop
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Checking for Pressed Keys
        pressed = pygame.key.get_pressed()

        if pressed[pygame.K_RIGHT]:
            x += speed
        if pressed[pygame.K_LEFT]:
            x -= speed
        if pressed[pygame.K_UP]:
            y -= speed
        if pressed[pygame.K_DOWN]:
            y += speed

        # Keeping the Sprite in the Screen
        x = min(max(0, x), screen_width - sprite_width)
        y = min(max(0, y), screen_height - sprite_height)

        # Changing the Colour of the Sprite
        if x == 0:
            current_colour = blue
        elif x == screen_width - sprite_width:
            current_colour = green
        elif y == 0:
            current_colour = purple
        elif y == screen_height - sprite_height:
            current_colour = red
        else:
            current_colour = white

        # Background Colour
        screen.fill(black)

        # Draw Solid and Outlined Shapes
        pygame.draw.circle(screen, green, (840, 640), 70)
        pygame.draw.circle(screen, blue, (160, 640), 70, 8)

        # Draw a Moving Sprite
        sprite = pygame.Rect(x, y, sprite_width, sprite_height)
        pygame.draw.rect(screen, current_colour, sprite)

        # Screen Speed and Updating the Screen
        pygame.display.flip()
        clock.tick(60)

    # Quit Pygame
    pygame.quit()

# Starting the Game
if __name__ == "__main__":
    main()
