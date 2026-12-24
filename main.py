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
        sprite_scale = 3
        self.facing_right = True
        for i in range(1, 5):
            img = pygame.image.load(
                os.path.join("images", "ginger", f"walk_{i}.png")
            ).convert_alpha()
            img = pygame.transform.scale(
                img, (img.get_width() * sprite_scale, img.get_height() * sprite_scale)
            )
            self.images.append(img)

        idle = pygame.image.load(
            os.path.join("images", "ginger", "idle.png")
        ).convert_alpha()
        self.idle_image = pygame.transform.scale(
            idle, (idle.get_width() * sprite_scale, idle.get_height() * sprite_scale)
        )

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
            if self.frame >= len(self.images) * ani:
                self.frame = 0
            self.image = self.images[self.frame // ani]
        # Left
        elif self.movex < 0:
            self.facing_right = False
            self.frame += 1
            if self.frame >= len(self.images) * ani:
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


# class Enemy(pygame.srite.Sprite):
#     def __init__(self):


# SETTING
clock = pygame.time.Clock()
pygame.init()
world = pygame.display.set_mode([worldx, worldy])
backdrop = pygame.image.load(os.path.join("images", "stage_v2.jpeg")).convert()
backdrop = pygame.transform.smoothscale(backdrop, (worldx, worldy))
backdropbox = world.get_rect()
player = Player()
player.rect.x = 60
player.rect.bottom = 640
player_list = pygame.sprite.Group()
player_list.add(player)
steps = 2
# enemy = Enemy()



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
    # enemy.update()
    player_list.draw(world)
    pygame.display.flip()
    clock.tick(fps)
