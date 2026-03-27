import pygame
import random

pygame.init()

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption('Collider Test!')

##create a player rectangle and a target
rect_1 = pygame.Rect(0,0,25,25)

obstacles = []
for _ in range(16):
    obstacle_rect = pygame.Rect(random.randint(0,500), random.randint(0,300), 25, 25)
    obstacles.append(obstacle_rect)


#define colors
BG = (50, 50, 50)
GREEN = (0,255,0)
RED = (255,0,0)
BLUE = (0,0,255)

#hide mouse cursor
pygame.mouse.set_visible(False)

run = True
while run:

    #update background
    screen.fill(BG)

    #set color
    col = GREEN

    for obstacle in obstacles:
        if rect_1.colliderect(obstacle):
            col = RED

    #get the mouse coordinates and use them to position the rectangle
    pos = pygame.mouse.get_pos()
    rect_1.center = pos

    #draw all rectangles
    pygame.draw.rect(screen, col, rect_1)

    for obstacle in obstacles:
        pygame.draw.rect(screen, BLUE, obstacle)

    #Update
    pygame.display.flip()

    #Check for Events
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False
                pygame.quit()