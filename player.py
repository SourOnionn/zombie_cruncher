import pygame

from settings import PLAYER_DIR, WEAPONS_DIR, TILE_SIZE
from animation import Animation
from weapon import Pistol

class Player:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.speed = 175

        self.hp = 100
        self.max_hp = 100
        self.invulnerable_duration = 1.0
        self.invulnerable_timer = 0.0

        self.animations = {
            "idle": Animation(f"{PLAYER_DIR}/Player_idle.png", TILE_SIZE, TILE_SIZE, 0.15, scale=1.5),
            "run": Animation(f"{PLAYER_DIR}/Player_run.png", TILE_SIZE, TILE_SIZE, 0.08, scale=1.5),
            "hurt": Animation(f"{PLAYER_DIR}/Player_Hit.png", TILE_SIZE, TILE_SIZE, 0.15, scale=1.5)
        }
        self.state = "idle"
        self.facing_left = False

        self.rect = pygame.Rect(0, 0, 28, 28)
        self.rect.center = self.pos

        self.weapon = Pistol(f"{WEAPONS_DIR}/Pistol_Shoot.png", frame_index=4, scale=2, cooldown=1.5)

    def take_damage(self, amount):
        if self.invulnerable_timer < self.invulnerable_duration:
            return

        self.hp -= amount
        self.invulnerable_timer = 0
        self.state = "hurt"
        print(self.hp)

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

    def update(self, dt, world_mouse_pos):
        self.handle_input(dt)
        self.animations[self.state].update(dt)
        self.weapon.update(self.pos, world_mouse_pos, dt)

        if pygame.mouse.get_pressed()[0]:
            self.weapon.shoot()

        if self.invulnerable_timer < self.invulnerable_duration:
            self.invulnerable_timer += dt

        self.rect.center = self.pos

    def draw(self, surface, camera):
        frame = self.animations[self.state].get_current_frame()

        if not self.facing_left:
            frame = pygame.transform.flip(frame, True, False)

        screen_pos = camera.apply(self.pos)
        rect = frame.get_rect(center=screen_pos)
        surface.blit(frame, rect)

        self.weapon.draw(surface, camera, self.pos)
