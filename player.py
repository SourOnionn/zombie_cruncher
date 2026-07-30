import pygame

from settings import PLAYER_DIR, TILE_SIZE
from animation import Animation

class Player:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.speed = 175

        self.animations = {
            "idle": Animation(f"{PLAYER_DIR}/Player_idle.png", TILE_SIZE, TILE_SIZE, 0.15, scale=1.5),
            "run": Animation(f"{PLAYER_DIR}/Player_run.png", TILE_SIZE, TILE_SIZE, 0.08, scale=1.5)
        }
        self.state = "idle"
        self.facing_left = False

    def handle_input(self, dt):
        keys = pygame.key.get_pressed()

        direction = pygame.Vector2()

        if keys[pygame.K_a]:
            direction.x -= 1
        if keys[pygame.K_d]:
            direction.x += 1
        if keys[pygame.K_w]:
            direction.y -= 1
        if keys[pygame.K_s]:
            direction.y += 1

        if direction.length() > 0:
            direction.normalize_ip()

            self.pos += direction * self.speed * dt

            if direction.x < 0:
                self.facing_left = True
            elif direction.x > 0:
                self.facing_left = False

        new_state = "run" if direction.length() else "idle"
        if new_state != self.state:
            self.state = new_state
            self.animations[self.state].reset()

    def update(self, dt):
        self.handle_input(dt)
        self.animations[self.state].update(dt)

    def draw(self, surface, camera):
        frame = self.animations[self.state].get_current_frame()

        if not self.facing_left:
            frame = pygame.transform.flip(frame, True, False)

        screen_pos = camera.apply(self.pos)
        surface.blit(frame, screen_pos)
