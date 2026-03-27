import pygame
import random

SCREEN_SIZE = (1440,900)

BLACK = (0,0,0)
OFFWHITE = (245,245,245)
GREENSCREEN = (0,175,0)

CALM_BLUE = (90,150,200)

BG = CALM_BLUE

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
button_font = pygame.font.SysFont(None, 32)
title_font = pygame.font.SysFont(None, 64)  # Use default font (None) with size 100


def find_all_colliders(actor_list):
    """returns list of all pairs of objects that are colliding"""
    actor_rects = [for a in actor_list a.get_bbox()]
    collision_pairs = []
    for i, r in enumerate(actor_rects):
        # check for collsions with the other obj
        collision_indices = r.collisionlistall(actor_rects)
        collision_indices.remove(i) # get rid of self collisions
        for j in collision_indices:
            collision_pairs.append ( (actor_list[i], actor_list[j]) )
    return collision_pairs
class Critter(object):
    def __init__(self, img, x, y):
        self.img = img
        self.x = x
        self.y = y
        self.spd_vx = random.randint(1,5)
        self.spd_vy = random.randint(1,5)

    def get_hitbox(self):
        """returns (left_x, right_x, top_y, bottom_y)"""
        return self.img.get_rect(center=(self.x, self.y))

    def draw(self, surface):
        surface.blit(self.img, (self.x,self.y))

    def update(self):
        # self.spd_vy += 1 ## Gravity
        self.x += self.spd_vx
        self.y += self.spd_vy

        if self.x < 0 or self.x > SCREEN_SIZE[0]-self.img.get_width():
            self.spd_vx = self.spd_vx*-1
            self.x += self.spd_vx

        if self.y < 0 or self.y > SCREEN_SIZE[1]-self.img.get_height():
            self.spd_vy = self.spd_vy*-1
            self.y += self.spd_vy

class Button:
    def __init__(self, text, x, y, w, h):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()[0]

        # Decide button color based on state
        if self.rect.collidepoint(mouse_pos):
            if mouse_pressed:
                color = (200, 200, 200)   # pressed
            else:
                color = (220, 220, 220)   # hover
        else:
            color = OFFWHITE              # normal

        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 3)

        text_surface = button_font.render(self.text, True, BLACK)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self):
        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()[0]

        return self.rect.collidepoint(mouse_pos) and mouse_pressed
def main_loop():

    print("Running!")
    game_state = "menu" ## Starts on main menu

    text_surface = title_font.render('Critters Vrs 0.1', True, (255, 0, 0))  # Red text

    start_button = Button("Start Game", 600, 350, 240, 80)
    settings_button = Button("Settings", 600, 450, 240, 80)
    data_button = Button("Data", 600, 550, 240, 80)
    quit_button = Button("Quit", 600, 650, 240, 80)

    while True:
        if game_state == "menu":

            menu_buttons = [start_button, settings_button, data_button, quit_button]

            ## Clear the Screen
            BG = CALM_BLUE
            screen.fill(BG)

            ## Initialize the Critters
            critters = []
            NUM_CRITTERS = 1
            critter_image = pygame.image.load("cat.png")

            c = Critter(critter_image, random.randint(1, 1440 - 128), random.randint(1, 900 - 128))

            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()

                    if start_button.is_clicked():
                        game_state = "start"
                    if settings_button.is_clicked():
                        game_state = "settings"
                    if data_button.is_clicked():
                        game_state = "data"
                    if quit_button.is_clicked():
                        pygame.quit()
                        return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        return
                if event.type == pygame.QUIT:
                    return

            ## Update Everything
            for critter in critters:
                critter.update()

            ## check for collisions

            ## handle collisions

            ## Draw Everything
            for critter in critters:
                critter.draw(screen)

            for button in menu_buttons:
                button.draw(screen)

            ## Draw Text
            text_rect = text_surface.get_rect(center=(200, 50))
            screen.blit(text_surface, text_rect)  # Blit the text surface at the calculated position

            ## Flip it with the old one
            pygame.display.flip()
            pygame.time.delay(100)
        elif game_state == "start":
            print ("Game has started...")
            ## Clear the Screen
            BG = BLACK
            screen.fill(BG)

            ## Update Everything
            for critter in critters:
                critter.update()

            ## check for collisions

            ## handle collisions

            ## Draw Everything
            for critter in critters:
                critter.draw(screen)

            ## Draw Text
            text_rect = text_surface.get_rect(center=(200, 50))
            screen.blit(text_surface, text_rect)  # Blit the text surface at the calculated position

            ## Flip it with the old one
            pygame.display.flip()
            pygame.time.delay(40)

            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()

                    if start_button.is_clicked(mouse_pos):
                        game_state = "start"
                    if settings_button.is_clicked(mouse_pos):
                        game_state = "settings"
                    if data_button.is_clicked(mouse_pos):
                        game_state = "data"
                    if quit_button.is_clicked(mouse_pos):
                        pygame.quit()
                        return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        return
        elif game_state == "settings":
            print ("opening settings menu!")
            return
        elif game_state == "data":
            print ("data menu!")
            return
        else:
            pass


main_loop()