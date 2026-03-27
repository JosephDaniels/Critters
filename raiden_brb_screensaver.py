import pygame
import random

SCREEN_SIZE = (1440,900)

BLACK = (0,0,0)
OFFWHITE = (245,245,245)
GREENSCREEN = (0,175,0)

CALM_BLUE = (90,150,200)

BACKGROUND_COLOUR = CALM_BLUE

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)

font = pygame.font.SysFont(None, 100) # Use default font (None) with size 100
text_surface = font.render('BRB, cat snack! :3', True, (255, 0, 0)) # Red text


NUM_CRITTERS = 20
class Critter(object):
    def __init__(self,img, x, y):
        self.img = img
        self.x = x
        self.y = y
        self.spd_vx = random.randint(5,20)
        self.spd_vy = random.randint(5,20)

    def draw(self, surface):
        surface.blit(self.img, (self.x,self.y))

    def update(self):
        self.spd_vy += 1
        self.x += self.spd_vx
        self.y += self.spd_vy

        if self.x < 0 or self.x > SCREEN_SIZE[0]-self.img.get_width():
            self.spd_vx = self.spd_vx*-1
            self.x += self.spd_vx

        if self.y < 0 or self.y > SCREEN_SIZE[1]-self.img.get_height():
            self.spd_vy = self.spd_vy*-1
            self.y += self.spd_vy

def run_loop():

    print("Running!")
    critter_image = pygame.image.load("cat.png")
    c = Critter(critter_image, 320, 120)
    critters = []
    for i in range(NUM_CRITTERS):
        c = Critter(critter_image, random.randint(1,1440-128), random.randint(1,900-128))
        critters.append(c)

    while True:
        ## Clear the Screen
        screen.fill(BACKGROUND_COLOUR)

        ## Update Everything
        for critter in critters:
            critter.update()

        ## Draw Everything
        for critter in critters:
            critter.draw(screen)

        ## Draw Text
        text_rect = text_surface.get_rect(center=(700, 200))
        screen.blit(text_surface, text_rect)  # Blit the text surface at the calculated position

        ## Flip it with the old one
        pygame.display.flip()
        pygame.time.delay(40)

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
            if event.type == pygame.QUIT:
                return

run_loop()