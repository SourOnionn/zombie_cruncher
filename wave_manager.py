import random
import pygame
from zombie import ZOMBIE_CLASSES
from data_loader import load_json
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, WORLD_WIDTH, WORLD_HEIGHT, DATA_DIR

def get_spawn_position(player_pos):
    angle = random.uniform(0, 360)
    radius = max(SCREEN_WIDTH, SCREEN_HEIGHT) / 2 + 100

    offset = pygame.Vector2(radius, 0).rotate(angle)
    spawn_pos = player_pos + offset

    spawn_pos.x = max(0, min(spawn_pos.x, WORLD_WIDTH))
    spawn_pos.y = max(0, min(spawn_pos.y, WORLD_HEIGHT))

    return spawn_pos

class WaveManager:
    def __init__(self, zombies_group):
        self.zombies = zombies_group

        self.wave_number = 0
        self.zombies_left_to_spawn = 0

        self.spawn_timer = 0.0
        self.spawn_interval = 0.5

        self.intermission_timer = 0.0
        self.intermission_duration = 3.0

        self.state = "intermission"

        self.zombie_data = load_json(f"{DATA_DIR}/zombie_data.json")

    def update(self, dt, player_pos):
        if self.state == "spawning":
            self.spawn_timer += dt
            if self.spawn_timer >= self.spawn_interval:
                self.spawn_timer = 0
                self._spawn_zombie(player_pos)
                self.zombies_left_to_spawn -= 1

            if self.zombies_left_to_spawn <= 0:
                self.state = "waiting_for_clear"

        elif self.state == "waiting_for_clear":
            if len(self.zombies) == 0:
                self.state = "intermission"
                self.intermission_timer = self.intermission_duration

        elif self.state == "intermission":
            self.intermission_timer -= dt
            if self.intermission_timer <= 0:
                self._start_next_wave()

    def _get_wave_stats(self, zombie, wave_number):
        max_hp = int(zombie.max_hp + wave_number * 5 + wave_number ** 1.6)
        speed = zombie.speed + wave_number * 3
        damage = zombie.damage + wave_number * 2
        xp_value = zombie.xp_value + wave_number * 2
        return max_hp, speed, damage, xp_value

    def _get_zombie(self):
        keys = list(ZOMBIE_CLASSES.keys())
        weights = [ZOMBIE_CLASSES[key][1] for key in keys]

        key = random.choices(keys, weights=weights, k=1)[0]        
        zombie_class = ZOMBIE_CLASSES[key][0]

        return key, zombie_class

    def _start_next_wave(self):
        self.wave_number += 1
        self.zombies_left_to_spawn = 5 + self.wave_number * 2
        self.state = "spawning"

    def _spawn_zombie(self, player_pos):
        spawn_pos = get_spawn_position(player_pos)
        key, zombie_class = self._get_zombie()

        zombie = zombie_class(self.zombie_data[key], spawn_pos)

        zombie.pos = spawn_pos
        zombie.max_hp, zombie.speed, zombie.damage, zombie.xp_value = self._get_wave_stats(zombie, self.wave_number)

        self.zombies.add(zombie)