import pygame
import random

pygame.init()

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption('Collide Point Test!')

obstacles = []
for _ in range(16):
    obstacle_rect = pygame.Rect(random.randint(0,500), random.randint(0,300), 25, 25)
    obstacles.append(obstacle_rect)

line_start = (SCREEN_WIDTH/2, SCREEN_HEIGHT/2)


#define colors
BG = (50, 50, 50)
GREEN = (0,255,0)
RED = (255,0,0)
BLUE = (0,0,255)
WHITE = (255,255,255)

run = True
while run:

    #update background
    screen.fill(BG)

    pos = pygame.mouse.get_pos()
    pygame.draw.line(screen, WHITE, line_start, pos, 5)

    #draw all rectangles
    for obstacle in obstacles:
        if obstacle.clipline(line_start, pos):
            pygame.draw.rect(screen, RED, obstacle)
        else:
            pygame.draw.rect(screen, GREEN, obstacle)

    #Update
    pygame.display.flip()

    #Check for Events
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                print ("Left Mouse Button Clicked!")
                #Get Click pos
                click_pos = event.pos
                print(f"Clicked at coordinates: {click_pos}")
                for obstacle in obstacles:
                    if obstacle.collidepoint(click_pos):
                        obstacles.remove(obstacle)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False
                pygame.quit()