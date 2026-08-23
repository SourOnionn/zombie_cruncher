import pygame
import random

from settings import ZOMBIE_DIR, DEATH_VARIANTS, TILE_SIZE, SEPARATION_RADIUS, SEPARATION_WEIGHT, ANIMATIONS_DIR
from animation import Animation

class Zombie(pygame.sprite.Sprite):
    def __init__(self, pos, animation_path, stats, frame_size=(32, 32)):
        super().__init__()
        self.pos = pygame.Vector2(pos)
        self.speed = stats["speed"]

        self.hp = stats["hp"]
        self.max_hp = stats["hp"]
        self.damage = stats["damage"]

        self.xp_value = stats["xp_value"]

        self.detection_range = stats["detection_range"]
        self.stop_distance = stats["stop_distance"]

        self.animations = {
            "idle": Animation(f"{animation_path}/Zombie_Idle.png", TILE_SIZE, TILE_SIZE, 0.15, scale=1.5),
            "run": Animation(f"{animation_path}/Zombie_Run.png", TILE_SIZE, TILE_SIZE, 0.08, scale=1.5),
            "hit": Animation(f"{animation_path}/Zombie_Hit.png", TILE_SIZE, TILE_SIZE, 0.08, scale=1.5, loop=False),
            "death": Animation(f"{animation_path}/Zombie_Death.png", TILE_SIZE, TILE_SIZE, 0.1, scale=1.5, loop=False),
            "knocked": Animation(f"{animation_path}/Zombie_Knocked.png", TILE_SIZE, TILE_SIZE, 0.8, scale=1.5, loop=False)
        }
        self.state = "idle"
        self.facing_left = False

        self.hit_timer = 0.0
        self.hit_duration = 0.25

        self.is_dying = False

        self.rect = pygame.Rect(0, 0, 28, 28)
        self.rect.center = self.pos

    def take_damage(self, amount):
        if self.is_dying:
            return
        
        self.hp -= amount

        if self.hp <= 0:
            self.is_dying = True
            self.state = "death"
            self.animations["death"].reset()
        else:
            if self.state != "hit" or self.animations["hit"].finished:
                self.state = "hit"
                self.animations["hit"].reset()

    def _get_separation_vector(self, all_zombies):
        push = pygame.Vector2()

        for other in all_zombies:
            if other is self or other.is_dying:
                continue

            offset = self.pos - other.pos
            distance = offset.length()

            if 0 < distance < SEPARATION_RADIUS:
                push += offset.normalize() * (SEPARATION_RADIUS - distance)

        return push

    def chasing(self, dt, player_pos, all_zombies):
        chase_direction = player_pos - self.pos
        chase_distance = chase_direction.length()

        is_chasing = self.stop_distance < chase_distance <= self.detection_range

        if is_chasing:
            chase_direction = chase_direction.normalize()
            separation = self._get_separation_vector(all_zombies) * SEPARATION_WEIGHT

            move_vector = chase_direction + separation
            if move_vector.length_squared() > 0:
                move_vector.normalize_ip()
                self.pos += move_vector * self.speed * dt

            if move_vector.x < 0:
                self.facing_left = True
            elif move_vector.x > 0:
                self.facing_left = False

        new_state = "run" if is_chasing else "idle"
        if new_state != self.state:
            self.state = new_state
            self.animations[self.state].reset()

    def update(self, dt, player_pos, all_zombies):

        if self.is_dying:
            self.animations["death"].update(dt)
            if self.animations["death"].finished:
                self.kill()
            return

        if self.state == "hit":
            self.animations["hit"].update(dt)
            self.rect.center = self.pos

            if not self.animations["hit"].finished:
                return

        self.chasing(dt, player_pos, all_zombies)
        self.animations[self.state].update(dt)
        
        self.rect.center = self.pos

    def draw(self, surface, camera):
        frame = self.animations[self.state].get_current_frame()

        if not self.facing_left:
            frame = pygame.transform.flip(frame, True, False)

        screen_pos = camera.apply(self.pos)
        rect = frame.get_rect(center=screen_pos)
        surface.blit(frame, rect)

class Zombie1(Zombie):
    def __init__(self, stats, pos):
        super().__init__(
            animation_path=f"{ANIMATIONS_DIR}/Zombie_Character_32x32/Zombie1",
            stats=stats,
            pos=pos
        )

class Zombie2(Zombie):
    def __init__(self, stats, pos):
        super().__init__(
            animation_path=f"{ANIMATIONS_DIR}/Zombie_Character_32x32/Zombie2",
            stats=stats,
            pos=pos
        )

class Zombie3(Zombie):
    def __init__(self, stats, pos):
        super().__init__(
            animation_path=f"{ANIMATIONS_DIR}/Zombie_Character_32x32/Zombie3",
            stats=stats,
            pos=pos
        )

class Zombie4(Zombie):
    def __init__(self, stats, pos):
        super().__init__(
            animation_path=f"{ANIMATIONS_DIR}/Zombie_Character_32x32/Zombie4",
            stats=stats,
            pos=pos
        )

ZOMBIE_CLASSES = {
    "zombie1": (Zombie1, 55),
    "zombie2": (Zombie2, 30),
    "zombie3": (Zombie3, 10),
    "zombie4": (Zombie4, 5)
}