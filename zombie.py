import pygame

from settings import ZOMBIE_DIR, TILE_SIZE
from animation import Animation

class Zombie(pygame.sprite.Sprite):
    def __init__(self, x, y, speed=80, hp=30, damage=10, detection_range=4000, stop_distance=TILE_SIZE/2):
        super().__init__()
        self.pos = pygame.Vector2(x, y)
        self.speed = speed

        self.hp = hp
        self.max_hp = hp
        self.damage = damage

        self.detection_range = detection_range
        self.stop_distance = stop_distance

        self.animations = {
            "idle": Animation(f"{ZOMBIE_DIR}/Zombie_Idle.png", TILE_SIZE, TILE_SIZE, 0.15, scale=1.5),
            "run": Animation(f"{ZOMBIE_DIR}/Zombie_run.png", TILE_SIZE, TILE_SIZE, 0.08, scale=1.5)
        }
        self.state = "idle"
        self.facing_left = False

        self.rect = pygame.Rect(0, 0, 28, 28)
        self.rect.center = self.pos

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp <= 0:
            self.kill()

    def chasing(self, dt, player_pos):
        direction = player_pos - self.pos
        distance = direction.length()

        is_chasing = self.stop_distance < distance <= self.detection_range

        if is_chasing:
            direction = direction.normalize()
            self.pos += direction * self.speed * dt

            if direction.x < 0:
                self.facing_left = True
            elif direction.x > 0:
                self.facing_left = False

        new_state = "run" if is_chasing else "idle"
        if new_state != self.state:
            self.state = new_state
            self.animations[self.state].reset()

    def update(self, dt, player_pos):
        self.chasing(dt, player_pos)
        self.animations[self.state].update(dt)
        
        self.rect.center = self.pos

    def draw(self, surface, camera):
        frame = self.animations[self.state].get_current_frame()

        if not self.facing_left:
            frame = pygame.transform.flip(frame, True, False)

        screen_pos = camera.apply(self.pos)
        rect = frame.get_rect(center=screen_pos)
        surface.blit(frame, rect)
