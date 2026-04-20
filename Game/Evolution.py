import pygame


pygame.init()


screen_dimentions = (800,600)
max_framerate = 60

display = pygame.display.set_mode(screen_dimentions)
clock = pygame.time.Clock()


run = True
while run:
    clock.tick(max_framerate)
    for event in pygame.event.get():
        if event == pygame.QUIT:
            run = False

        
