import pygame
pygame.init()
class Controls():
    def __init__(self):
        self.forward = False
        self.backward = False
        self.left = False
        self.right = False

    def update(self):
        keys = pygame.key.get_pressed()
        self.forward = keys[pygame.K_w]
        self.backward = keys[pygame.K_s]
        self.left = keys[pygame.K_a]
        self.right = keys[pygame.K_d]
        if keys[pygame.K_ESCAPE]:
            pygame.quit()
            exit()

