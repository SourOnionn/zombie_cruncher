import pygame
import math

class Bullet(pygame.sprite.Sprite):
    def __init__(self, patchset_path, size, row, col, direction, pos, damage, penetration, speed=600, max_range=500, scale=1):
        super().__init__()
        sheet = pygame.image.load(patchset_path).convert_alpha()

        frame = pygame.Surface(size, pygame.SRCALPHA)
        source_rect = pygame.Rect(row * size[0], col * size[1], size[0], size[1])
        frame.blit(sheet, (0, 0), source_rect)

        if scale != 1:
            frame = pygame.transform.scale(frame, (size[0] * scale, size[1] * scale))

        self.base_image = frame

        self.pos = pygame.Vector2(pos)
        self.start_pos = self.pos.copy()

        self.player_pos = self.pos.copy()
        self.direction = pygame.Vector2(direction)
        self.speed = speed

        self.max_range = max_range
        self.damage = damage
        self.penetration = penetration

        self.rect = pygame.Rect(0, 0, 8, 8)
        self.rect.center = self.pos
 
    def update(self, dt):
        if self.direction.length_squared() > 0:
            self.direction = self.direction.normalize()
        self.pos += self.direction * self.speed * dt
        self.rect.center = self.pos

        if self.pos.distance_to(self.start_pos) >= self.max_range:
            self.kill()

    def draw(self, surface, camera):
        image = self.base_image

        screen_pos = camera.apply(self.pos)
        rect = image.get_rect(center=screen_pos)

        surface.blit(image, rect)
