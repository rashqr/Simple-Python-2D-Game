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
ani = 8
main = True


# OBJECTS
class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.movex = 0
        self.movey = 0
        self.frame = 0
        self.images = []
        player_h = 72
        self.facing_right = True
        for i in range(1, 7):
            img = pygame.image.load(
                os.path.join("images", f"player_walk_{i}.png")
            ).convert_alpha()
            img_w = int(img.get_width() * (player_h / img.get_height()))
            img = pygame.transform.scale(img, (img_w, player_h))
            self.images.append(img)

        idle = pygame.image.load(os.path.join("images", "player.png")).convert_alpha()
        idle_w = int(idle.get_width() * (player_h / idle.get_height()))
        self.idle_image = pygame.transform.scale(idle, (idle_w, player_h))

        self.image = self.idle_image
        self.rect = self.image.get_rect()

    def control(self, x, y):
        self.movex += x
        self.movey += y

    def update(self):
        self.rect.x = self.rect.x + self.movex
        self.rect.y = self.rect.y + self.movey
        # Right
        if self.movex > 0:
            self.facing_right = True
            self.frame += 1
            if self.frame > 3 * ani:
                self.frame = 0
            self.image = self.images[self.frame // ani]
        # Left
        elif self.movex < 0:
            self.facing_right = False
            self.frame += 1
            if self.frame > 3 * ani:
                self.frame = 0
            self.image = pygame.transform.flip(
                self.images[self.frame // ani], True, False
            )
        else:
            self.frame = 0
            if self.facing_right:
                self.image = self.idle_image
            else:
                self.image = pygame.transform.flip(self.idle_image, True, False)


# SETTING
clock = pygame.time.Clock()
pygame.init()
world = pygame.display.set_mode([worldx, worldy])
backdrop = pygame.image.load(os.path.join("images", "stage_v2.jpeg")).convert()
backdrop = pygame.transform.smoothscale(backdrop, (worldx, worldy))
backdropbox = world.get_rect()
player = Player()
player.rect.x = 0
player.rect.y = 542
player_list = pygame.sprite.Group()
player_list.add(player)
steps = 3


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
                player.control(-steps, 0)
            if event.key == pygame.K_RIGHT or event.key == ord("d"):
                player.control(steps, 0)
            if (
                event.key == pygame.K_UP
                or event.key == ord("w")
                or event.key == pygame.K_SPACE
            ):
                print("jump")

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == ord("a"):
                player.control(steps, 0)
            if event.key == pygame.K_RIGHT or event.key == ord("d"):
                player.control(-steps, 0)
            if event.key == ord("q"):
                pygame.quit()
                try:
                    sys.exit()
                finally:
                    main = False

    world.blit(backdrop, backdropbox)
    player.update()
    player_list.draw(world)
    pygame.display.flip()
    clock.tick(fps)
