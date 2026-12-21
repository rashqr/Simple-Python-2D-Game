# Copyright (c) 2026 rashqr
# Licensed under the MIT License. See LICENSE in the project root.

# LIBRARIES
import pygame
import sys
import os

# VARIABLES
worldx = 960
worldy = 720
fps = 60
ani = 4
main = True


# OBJECTS
class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        for i in range(1, 7):
            img = pygame.image.load(
                os.path.join("images", f"player_walk_{i}.png")
            ).convert_alpha()
            self.images.append(img)
        self.image = self.images[0]
        self.rect = self.image.get_rect()


# SETTING
clock = pygame.time.Clock()
pygame.init()
world = pygame.display.set_mode([worldx, worldy])
backdrop = pygame.image.load(os.path.join("images", "stage_v2.jpeg")).convert()
backdrop = pygame.transform.smoothscale(backdrop, (worldx, worldy))
backdropbox = world.get_rect()
player = Player()
player.rect.x = 0
player.rect.y = 0
player_list = pygame.sprite.Group()
player_list.add(player)


# MAIN LOOP
while main:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            try:
                sys.exit()
            finally:
                main = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT or event.key == ord("a"):
                print("left")
            if event.key == pygame.K_RIGHT or event.key == ord("d"):
                print("right")
            if (
                event.key == pygame.K_UP
                or event.key == ord("w")
                or event.key == pygame.K_SPACE
            ):
                print("jump")
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == ord("a"):
                print("left stop")
            if event.key == pygame.K_RIGHT or event.key == ord("d"):
                print("right stop")
            if event.key == ord("q"):
                pygame.quit()
                try:
                    sys.exit()
                finally:
                    main = False

    world.blit(backdrop, backdropbox)
    player_list.draw(world)
    pygame.display.flip()
    clock.tick(fps)
