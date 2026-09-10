import pygame
import math
import random

from bullet import Bullet
from settings import ITEM_AND_BULLETS_DIR, TILE_SIZE, SPRITES_DIR, ANIMATIONS_DIR
from animation import Animation

class Weapon:
    def __init__(self, sprite_path, animation_path, stats, frame_size=(32, 32), frame_index=1, frame_row=3, scale=3, angle_offset=0):
        sheet = pygame.image.load(sprite_path).convert_alpha()

        frame = pygame.Surface(frame_size, pygame.SRCALPHA)
        source_rect = pygame.Rect(frame_index * frame_size[0], frame_row * frame_size[1], *frame_size)
        frame.blit(sheet, (0, 0), source_rect)

        if scale != 1:
            frame = pygame.transform.scale(
                frame, (frame_size[0] * scale, frame_size[1] * scale)
            )

        self.base_image = frame

        self.animations = {
            "shoot": Animation(animation_path, TILE_SIZE, TILE_SIZE, 0.05, scale=scale, loop=False)
        }
        self.state = "sprite"

        self.angle_offset = angle_offset
        self.angle = 0

        self.direction = pygame.Vector2()
        self.player_pos = pygame.Vector2()

        self.bullets = pygame.sprite.Group()

        self.name = stats["name"]
        self.damage = stats["damage"]
        self.cooldown = 1 / stats["fire_rate"]
        self.range = stats["range"]
        self.penetration = stats["penetration"]
        self.crit_chance = stats["crit_chance"]
        self.crit_multiplier = stats["crit_multiplier"]
        self.magazine_size = stats["magazine_size"]
        self.reload_time = stats["reload_time"]
        self.bullet_speed = stats["bullet_speed"]
        self.projectile_count = stats["projectile_count"]

        self.timer = 0.0
        self.timer_between = 0

        self.bullets_left = 0

        self.ammo = self.magazine_size
        self.reload_start_ammo = self.ammo
        self.is_reloading = False
        self.reload_timer = 0.0

    def get_display_ammo(self):
        if not self.is_reloading:
            return self.ammo

        elapsed = self.reload_time - self.reload_timer
        progress = elapsed / self.reload_time if self.reload_time > 0 else 1
        progress = max(0.0, min(1.0, progress))

        bullets_mussing = self.magazine_size - self.reload_start_ammo
        return self.reload_start_ammo + int(progress * bullets_mussing)

    def start_reload(self):
        if self.is_reloading or self.ammo == self.magazine_size:
            return

        self.is_reloading = True
        self.reload_timer = self.reload_time
        self.reload_start_ammo = self.ammo

    def update(self, player_pos, target_pos, dt):
        direction = pygame.Vector2(target_pos - player_pos)
        if direction.length_squared() > 0:
            self.angle = math.degrees(math.atan2(-direction.y, direction.x)) + self.angle_offset
            self.direction = direction.normalize()

        self.player_pos = player_pos
        self.timer += dt

        self.bullets.update(dt)

        if self.is_reloading:
            self.reload_timer -= dt
            if self.reload_timer <= 0:
                self.ammo = self.magazine_size
                self.is_reloading = False

        if self.state == "shoot":
            self.animations["shoot"].update(dt)
            if self.animations[self.state].finished:
                self.state = "sprite"

    def draw(self, surface, camera, player_pos):
        if self.state == "sprite":
            image = self.base_image
        else:
            image = self.animations[self.state].get_current_frame()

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
    def __init__(self, stats):
        super().__init__(
            sprite_path=f"{SPRITES_DIR}/Weapons sprites (32x32).png",
            animation_path=f"{ANIMATIONS_DIR}/Weaonns_Sprites_32x32/Pistol_Shoot.png",
            stats=stats["pistol"],
            frame_index=1,
            frame_row=0,
            scale=2
        )

        self.upgrades_cap = {
            "fire rate": 1,
            "damage": 1,
            "critical chance": 1,
            "projectile count": 1,
            "penetration": 1
        }

        self.upgrades_count = {
            "fire rate": 0,
            "damage": 0,
            "critical chance": 0,
            "projectile count": 0,
            "penetration": 0
        }

    def shoot(self):
        if self.is_reloading:
            return

        if self.ammo <= 0:
            self.start_reload()
            return
        
        if self.timer >= self.cooldown:
            self.ammo -= 1
            self.bullets_left += self.projectile_count
            self.timer = 0.0

            if self.state != "shoot":
                self.state = "shoot"
                self.animations["shoot"].reset()

    def _fire_bullets(self):
        bullet = Bullet(ITEM_AND_BULLETS_DIR,
                        (16, 16), 3, 5,
                        self.direction, self.player_pos,
                        damage=self.damage,
                        penetration=self.penetration,
                        speed=self.bullet_speed,
                        max_range=self.range)
        self.bullets.add(bullet)

    def update(self, player_pos, mouse_pos, dt):
        super().update(player_pos, mouse_pos, dt)

        if self.bullets_left > 0:
            self.timer_between -= dt
        
        if self.timer_between < 0:
            self.timer_between = self.cooldown / (self.projectile_count + 1)
            self.bullets_left -= 1

            self._fire_bullets()

class Rifle(Weapon):
    def __init__(self, stats):
        super().__init__(
            sprite_path=f"{SPRITES_DIR}/Weapons sprites (32x32).png",
            animation_path=f"{ANIMATIONS_DIR}/Weaonns_Sprites_32x32/Rifle_Shoot.png",
            stats=stats["rifle"],
            frame_index=1,
            frame_row=1,
            scale=1.5
        )

        self.upgrades_cap = {
            "fire rate": 10,
            "damage": 10,
            "critical chance": 10,
            "projectile count": 4,
            "penetration": 3
        }

        self.upgrades_count = {
            "fire rate": 0,
            "damage": 0,
            "critical chance": 0,
            "projectile count": 0,
            "penetration": 0
        }

    def shoot(self):
        if self.is_reloading:
            return

        if self.ammo <= 0:
            self.start_reload()
            return
        
        if self.timer >= self.cooldown:
            self.ammo -= 1
            self.bullets_left += self.projectile_count
            self.timer = 0.0

            if self.state != "shoot":
                self.state = "shoot"
                self.animations["shoot"].reset()

    def _fire_bullets(self):
        bullet = Bullet(ITEM_AND_BULLETS_DIR,
                        (16, 16), 3, 5,
                        self.direction, self.player_pos,
                        damage=self.damage,
                        penetration=self.penetration,
                        speed=self.bullet_speed,
                        max_range=self.range)
        self.bullets.add(bullet)

    def update(self,  player_pos, mouse_pos, dt):
        super().update(player_pos, mouse_pos, dt)

        if self.bullets_left > 0:
            self.timer_between -= dt
        
        if self.timer_between < 0:
            self.timer_between = self.cooldown / (self.projectile_count + 1)
            self.bullets_left -= 1

            self._fire_bullets()

class Shotgun(Weapon):
    def __init__(self, stats):
        super().__init__(
            sprite_path=f"{SPRITES_DIR}/Weapons sprites (32x32).png",
            animation_path=f"{ANIMATIONS_DIR}/Weaonns_Sprites_32x32/Pump_Shoot.png",
            stats=stats["shotgun"],
            frame_index=3,
            frame_row=0,
            scale=1.5
        )

        self.upgrades_cap = {
            "fire rate": 10,
            "damage": 10,
            "critical chance": 10,
            "projectile count": 4,
            "penetration": 3
        }

        self.upgrades_count = {
            "fire rate": 0,
            "damage": 0,
            "critical chance": 0,
            "projectile count": 0,
            "penetration": 0
        }

    def shoot(self):
        if self.is_reloading:
            return

        if self.ammo <= 0:
            self.start_reload()
            return
        
        if self.timer >= self.cooldown:
            self.ammo -= 1
            self.timer = 0.0

            for _ in range(self.projectile_count):
                angle = random.uniform(-35, 35)
                direction = self.direction.rotate(angle)
                self._fire_bullets(direction)

            if self.state != "shoot":
                self.state = "shoot"
                self.animations["shoot"].reset()

    def _fire_bullets(self, direction):
        bullet = Bullet(ITEM_AND_BULLETS_DIR,
                        (16, 16), 3, 5,
                        direction, self.player_pos,
                        damage=self.damage,
                        penetration=self.penetration,
                        speed=self.bullet_speed,
                        max_range=self.range)
        self.bullets.add(bullet)

WEAPON_CLASSES = {
    "pistol": Pistol,
    "rifle": Rifle,
    "shotgun": Shotgun
}