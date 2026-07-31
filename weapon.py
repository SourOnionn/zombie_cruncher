import pygame
import math
from bullet import Bullet
from settings import ITEM_AND_BULLETS_DIR

class Weapon:
    def __init__(self, sprite_path, frame_size=(32, 32), frame_index=1, scale=1, angle_offset=0, cooldown=1.5):
        sheet = pygame.image.load(sprite_path).convert_alpha()

        frame = pygame.Surface(frame_size, pygame.SRCALPHA)
        source_rect = pygame.Rect(frame_index * frame_size[0], 0, *frame_size)
        frame.blit(sheet, (0, 0), source_rect)

        if scale != 1:
            frame = pygame.transform.scale(
                frame, (frame_size[0] * scale, frame_size[1] * scale)
            )

        self.base_image = frame
        self.angle_offset = angle_offset

        self.angle = 0
        self.direction = pygame.Vector2()
        self.player_pos = pygame.Vector2()

        self.bullets = pygame.sprite.Group()

        self.cooldown = cooldown
        self.timer = self.cooldown

    def update(self, player_pos, target_pos, dt):
        direction = pygame.Vector2(target_pos - player_pos)
        if direction.length_squared() > 0:
            self.angle = math.degrees(math.atan2(-direction.y, direction.x)) + self.angle_offset
            self.direction = direction.normalize()

        self.player_pos = player_pos
        self.timer += dt

        self.bullets.update(dt)

    def draw(self, surface, camera, player_pos):
        image = self.base_image

        facing_left = abs(self.angle) > 90
        if facing_left:
            image = pygame.transform.flip(image, False, True)
        rotated_image = pygame.transform.rotate(image, self.angle)

        screen_pos = camera.apply(player_pos)
        rect = rotated_image.get_rect(center=screen_pos)
        rect.x -= 5
        rect.y += 8
        surface.blit(rotated_image, rect)
        for bullet in self.bullets:
            bullet.draw(surface, camera)

class Pistol(Weapon):
    def __init__(self, sprite_path, frame_size=(32, 32), frame_index=1, scale=1, angle_offset=0, cooldown=1.5):
        super().__init__(sprite_path, frame_size, frame_index, scale, angle_offset, cooldown)

    def shoot(self):
        if self.timer >= self.cooldown:
            bullet = Bullet(ITEM_AND_BULLETS_DIR,
                            (16, 16), 3, 5,
                            self.direction, self.player_pos,
                            10, 1, speed=600, max_range=600, scale=1)
            self.bullets.add(bullet)
            self.timer = 0.0