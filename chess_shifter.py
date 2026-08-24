import pygame

pygame.init()

WIDTH = 800
HEIGHT = 800
screen = pygame.display.set_mode([WIDTH, HEIGHT])
font = pygame.font.Font('C:/Windows/Fonts/times.ttf', 20)
big_font = pygame.font.Font('C:/Windows/Fonts/times.ttf', 60)
timer = pygame.time.Clock()
fps = 60
# Game variables & images

# This is the main loop for the game
run = True
while run: 
    timer.tick(fps)
    screen.fill('dark green')

    # This is for event handling, mouse/keyboard etc
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.flip()
pygame.quit()


