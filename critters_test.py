import pygame
import random
import math

SCREEN_SIZE = (1440, 900)
BG = (90,150,200)

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()

class Critter(object):
    def __init__(self, img, x, y):
        self.img = img
        self.x = x
        self.y = y
        self.spd_vx = 3
        self.spd_vy = 3
        #Intelligence Stuff
        self.behaviour = "idle"
        self.idle_timer = 0
        self.destination = None

    def draw(self, surface):
        surface.blit(self.img, (self.x,self.y))

    def set_random_destination(self, min_radius_range, max_radius_range):
        dest_r = random.randint(min_radius_range,max_radius_range)
        random_angle = random.randint(0,360) # Finds random random angle
        dest_x = math.cos(random_angle)*dest_r + self.x
        dest_y = math.sin(random_angle)*dest_r + self.y
        destination = (dest_x,dest_y)

        # min_x = max(0, self.x - 200)
        # max_x = min(SCREEN_SIZE[0] - self.img.get_width(), self.x + 200)
        #
        # min_y = max(0, self.y - 200)
        # max_y = min(SCREEN_SIZE[1] - self.img.get_height(), self.y + 200)

        # destination = (
        #     random.randint(int(min_x), int(max_x)),
        #     random.randint(int(min_y), int(max_y))
        # )

        print(destination)
        return destination

    def update(self):
        if self.behaviour == "idle":
            print ("idle")
            self.idle_timer += 1
            if self.idle_timer > 100:
                self.destination = self.set_random_destination(min_radius_range=100,
                                                               max_radius_range=300,
                )
                self.behaviour = "wandering"
                print ("changed to wandering")

        if self.behaviour == "wandering":
            dx = self.destination[0] - self.x
            dy = self.destination[1] - self.y
            if abs(dx) < 5 and abs(dy) < 5:
                self.behaviour = "idle"
            else:
                if dx > 0:
                    self.x += self.spd_vx
                else:
                    self.x -= self.spd_vx

                if dy > 0:
                    self.y += self.spd_vy
                else:
                    self.y -= self.spd_vy

            if self.x < 0 or self.x > SCREEN_SIZE[0]-self.img.get_width():
                self.spd_vx = self.spd_vx*-1
                self.x += self.spd_vx

            if self.y < 0 or self.y > SCREEN_SIZE[1]-self.img.get_height():
                self.spd_vy = self.spd_vy*-1
                self.y += self.spd_vy

            if self.x == self.destination[0]:
                if self.y == self.destination[1]:
                    self.idle_timer+=1
                    if self.idle_timer>100:
                        self.behaviour="idle"



critter_image = pygame.image.load("cat.png")
c = Critter(critter_image, random.randint(1, 1440 - 128), random.randint(1, 900 - 128))
def main():

    running = True

    while running:

        # --- EVENTS ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # --- DRAW ---
        screen.fill(BG)

        # --- UPDATE ---
        c.draw(screen)
        c.update()

        pygame.display.flip()

        # --- FRAME LIMIT ---
        clock.tick(60)

    pygame.quit()


main()