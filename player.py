import pygame

from settings import PLAYER_DIR, WEAPONS_DIR, TILE_SIZE
from animation import Animation
from weapon import WEAPON_CLASSES

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, weapon_data, weapon_key="pistol"):
        super().__init__()
        self.pos = pygame.Vector2(x, y)

        self.hp = 100
        self.max_hp = 100
        self.hp_regen_rate = 0.8

        self.armor = 0

        self.money_multiplier = 1.0

        self.xp = 0
        self.level = 1
        self.xp_to_next_level = 100
        self.pending_level_up = False

        self.base_speed = 120
        self.speed = self.base_speed
        self.sprint_multipler = 1.6

        self.max_stamina = 100
        self.stamina = self.max_stamina
        self.stamina_drain_rate = 30
        self.stamina_regen_rate = 10

        self.level = 1
        self.money = 0
        self.zombies_killed = 0
        self.xp_multiplier = 1.0

        self.upgrades_cap = {
            "hp": None,
            "movement speed": 10,
            "armor": 1,
            "xp": 1,
            "money": 1
        }

        self.upgrades_count = {
            "hp": 0,
            "movement speed": 0,
            "armor": 0,
            "xp": 0,
            "money": 0
        }

        self.invulnerable_duration = 1.0
        self.invulnerable_timer = 0.0

        self.animations = {
            "idle": Animation(f"{PLAYER_DIR}/Player_idle.png", TILE_SIZE, TILE_SIZE, 0.15, scale=1.5),
            "run": Animation(f"{PLAYER_DIR}/Player_run.png", TILE_SIZE, TILE_SIZE, 0.08, scale=1.5),
            "hit": Animation(f"{PLAYER_DIR}/Player_Hit.png", TILE_SIZE, TILE_SIZE, 0.08, scale=1.5, loop=False),
            "death": Animation(f"{PLAYER_DIR}/Player_Death.png", TILE_SIZE, TILE_SIZE, 0.1, scale=1.5, loop=False)
        }
        self.state = "idle"
        self.facing_left = False

        self.hit_timer = 0.0
        self.hit_duration = 0.25

        self.is_dying = False
        self.is_dead = False

        self.rect = pygame.Rect(0, 0, 28, 28)
        self.rect.center = self.pos

        weapon_class = WEAPON_CLASSES[weapon_key]
        self.weapon = weapon_class(weapon_data)

    def gain_xp(self, amount):
        self.xp += amount * self.money_multiplier

        while self.xp >= self.xp_to_next_level:
            self.xp -= self.xp_to_next_level
            self.level += 1
            self.xp_to_next_level = int(self.xp_to_next_level * 1.25)
            self.pending_level_up = True

    def take_damage(self, amount):
        if self.is_dying or self.invulnerable_timer > 0:
            return

        reduced_amount = max(1, amount - self.armor)
        self.hp -= reduced_amount
        self.invulnerable_timer = self.invulnerable_duration

        if self.hp <= 0:
            self.hp = 0
            self.is_dying = True
            self.state = "death"
            self.animations["death"].reset()
        else:
            self.hit_timer = self.hit_duration
            if self.state != "hit":
                self.state = "hit"
                self.animations["hit"].reset()

    def handle_input(self, dt):
        keys = pygame.key.get_pressed()

        direction = pygame.Vector2()

        if keys[pygame.K_a]: direction.x -= 1
        if keys[pygame.K_d]: direction.x += 1
        if keys[pygame.K_w]: direction.y -= 1
        if keys[pygame.K_s]: direction.y += 1

        if keys[pygame.K_r]: self.weapon.start_reload()

        is_moving = direction.length_squared() > 0
        wants_sprint = keys[pygame.K_LSHIFT] and is_moving and self.stamina > 0

        if wants_sprint:
            self.speed = self.base_speed * self.sprint_multipler
            self.stamina = max(0, self.stamina - self.stamina_drain_rate * dt)

            if self.stamina <= 0:
                self.speed = self.base_speed

        else:
            self.speed = self.base_speed
            self.stamina = min(self.max_stamina, self.stamina + self.stamina_regen_rate * dt)

        if is_moving:
            direction.normalize_ip()
            self.pos += direction * self.speed * dt

            if direction.x < 0:
                self.facing_left = True
            elif direction.x > 0:
                self.facing_left = False

        new_state = "run" if is_moving else "idle"

        if new_state != self.state:
            self.state = new_state
            self.animations[self.state].reset()

    def update(self, dt, world_mouse_pos):

        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= dt

        if self.is_dying:
            self.animations["death"].update(dt)
            if self.animations["death"].finished:
                self.is_dead = True
            self.rect.center = self.pos
            return

        if self.hit_timer > 0:
            self.hit_timer -= dt
            self.animations["hit"].update(dt)
        else:
            self.handle_input(dt)
            self.animations[self.state].update(dt)

        self.weapon.update(self.pos, world_mouse_pos, dt)

        if pygame.mouse.get_pressed()[0]:
            self.weapon.shoot()

        if not self.is_dying:
            self.hp = min(self.max_hp, self.hp + self.hp_regen_rate * dt)

        self.rect.center = self.pos

    def draw(self, surface, camera):
        frame = self.animations[self.state].get_current_frame()

        if not self.facing_left:
            frame = pygame.transform.flip(frame, True, False)

        screen_pos = camera.apply(self.pos)
        rect = frame.get_rect(center=screen_pos)
        surface.blit(frame, rect)

        self.weapon.draw(surface, camera, self.pos)
