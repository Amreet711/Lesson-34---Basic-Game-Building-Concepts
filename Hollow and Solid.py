import pygame
pygame.init()
window = pygame.display.set_mode((400, 400))
window.fill((225,225,225))
pygame.draw.circle(window, (0, 125, 50), (100,100),50)
pygame.draw.circle(window, (0, 125, 50), (300,300),50, 3)
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()

