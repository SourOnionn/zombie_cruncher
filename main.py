import pygame
import sys
import random

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BLACK, TILE_SIZE, TILESHEETS_DIR, WORLD_COLS, WORLD_ROWS, WORLD_WIDTH, WORLD_HEIGHT, WEAPONS_CONFIG_PATH, FONTS_DIR, WHITE, ITEM_AND_BULLETS_DIR
from tiles_config import GROUND_CLEAN, GROUND_FLAT, DIRTY_FILL, SAND_FILL, PROPS, DIRTY_MESS
from map import TileMap, ObjectMap
from player import Player
from camera import Camera
from zombie import Zombie
from ui import Bar, StatsPanel, AmmoDisplay, health_color, stamina_color
from wave_manager import WaveManager
from data_loader import load_json
from level_up_menu import LevelUpMenu
from upgrades import get_random_upgrades
from weapon_select_menu import WeaponSelectMenu
from main_menu import MainMenu
from pause_menu import PauseMenu
from game_over_screen import GameOverScreen

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Zombie Cruncher")
        self.clock = pygame.time.Clock() 
        self.running = True

        self.weapon_data = load_json(WEAPONS_CONFIG_PATH)

        self.game_state = "main_menu"
        self.main_menu = MainMenu()
        self.weapon_select_menu = WeaponSelectMenu(self.weapon_data)
        self.level_up_menu = LevelUpMenu()
        self.current_upgrades = []
        self.pause_menu = PauseMenu()
        self.current_weapon_key = None
        self.game_over_screen = GameOverScreen()

    def format_time(self, seconds):
        minutes = int(seconds) // 60
        secs = int(seconds) % 60
        return f"{minutes:02d}:{secs:02d}"

    def _start_new_game(self, weapon_key):
        self.current_weapon_key = weapon_key

        self.survival_time = 0.0

        self.tilemap = self._create_test_map()
        self.objectmap = self._create_test_object_map()

        self.player = Player(WORLD_WIDTH // 2, WORLD_HEIGHT // 2, self.weapon_data, weapon_key)
        self.camera = Camera()

        self.zombies = pygame.sprite.Group()
        self.wave_manager = WaveManager(self.zombies)

        self.player_healthbar = Bar(x=20, y= 20, width=250, height=30, max_value=self.player.max_hp, get_color=health_color)
        self.player_staminabar = Bar(x=20, y= 54, width=250, height=16, max_value=self.player.max_stamina, get_color=stamina_color, show_text=False)

        self.player_stats_panel = StatsPanel(20, SCREEN_HEIGHT // 2 - 90, 220)
        weapon_stats_panel_y = SCREEN_HEIGHT // 2 - 90 + self.player_stats_panel.get_height(7) + 15
        self.weapon_stats_panel = StatsPanel(20, weapon_stats_panel_y, 220)

        self.hud_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Regular.ttf", 15)
        self.xp_bar = Bar(SCREEN_WIDTH - 270, SCREEN_HEIGHT // 2 - 15, 250, 28, self.player.xp_to_next_level,
                            get_color=lambda ratio: (100, 100, 255), show_text=False)

        self.ammo_display = AmmoDisplay(ITEM_AND_BULLETS_DIR)

        self.game_state = "playing"

    def handle_collisions(self):

        hits = pygame.sprite.groupcollide(self.player.weapon.bullets, self.zombies, False, False)

        for bullet, hit_zombies in hits.items():
            for zombie in hit_zombies:
                if zombie.is_dying:
                    continue
                if bullet.penetration <= 0:
                    break
                zombie.take_damage(bullet.damage)
                bullet.penetration -= 1

                if zombie.is_dying:
                    self.player.zombies_killed += 1
                    self.player.money += 5
                    self.player.gain_xp(zombie.xp_value)

            if bullet.penetration <= 0:
                bullet.kill()

        colliding_zombie = pygame.sprite.spritecollideany(self.player, self.zombies)
        if colliding_zombie is not None and not colliding_zombie.is_dying:
            self.player.take_damage(colliding_zombie.damage)

    def _create_test_map(self):
        cols = WORLD_COLS
        rows = WORLD_ROWS

        map_data = [[None for _ in range(cols)] for _ in range(rows)]

        tileset_path = f"{TILESHEETS_DIR}/Wasteland_Tileset_32x32.png"
        tilemap = TileMap(tileset_path, map_data)

        tilemap.fill_area(0, 0, cols, rows, DIRTY_FILL)
        tilemap.mess_generation(DIRTY_FILL, DIRTY_MESS, 0.05)

        for _ in range(random.randint(5, 20)):

            tilemap.random_walk(random.randint(0, WORLD_COLS - 1), random.randint(0, WORLD_ROWS - 1),
                                random.randint(3, 500),
                                SAND_FILL)

        tilemap.random_walk(20, 20, 50, [GROUND_CLEAN["center"]])
        tilemap.apply_edges(GROUND_CLEAN["center"], GROUND_CLEAN)

        return tilemap

    def _create_test_object_map(self):
        cols = WORLD_COLS
        rows = WORLD_ROWS

        object_data = [[None for _ in range(cols)] for _ in range(rows)]

        objectset_path = f"{TILESHEETS_DIR}/Wasteland_Tileset_32x32.png"
        objectmap = ObjectMap(objectset_path, object_data)

        objectmap.mess_generation([
            GROUND_CLEAN, GROUND_FLAT, DIRTY_FILL, DIRTY_MESS, SAND_FILL
        ], PROPS["wood"], 0.003, self.tilemap)

        objectmap.mess_generation([
                    GROUND_CLEAN, GROUND_FLAT, DIRTY_FILL, DIRTY_MESS, SAND_FILL
                ], PROPS["broken_sign"], 0.002, self.tilemap)

        return objectmap

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000
            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()
        sys.exit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_state == "main_menu":
                    action = self.main_menu.get_clicked_action(event.pos)
                    if action == "start":
                        self.game_state = "weapon_select"
                    elif action == "quit":
                        self.running = False

                elif self.game_state == "weapon_select":
                    weapon_key = self.weapon_select_menu.get_selected_weapon_key(event.pos)
                    if weapon_key is not None:
                        self._start_new_game(weapon_key)
                
                elif self.game_state == "level_up":
                    selected = self.level_up_menu.get_selected_index(event.pos)
                    if selected is not None:
                        self.current_upgrades[selected]["apply"](self.player)
                        self.game_state = "playing"

                elif self.game_state == "pause":
                    action = self.pause_menu.get_selected_action(event.pos)
                    if action is not None:
                        if action == "restart":
                            self._start_new_game(self.current_weapon_key)
                            return
                        elif action == "quit":
                            self.running = False
                        self.game_state = action

                elif self.game_state == "game_over":
                    action = self.game_over_screen.get_selected_action(event.pos)
                    if action is not None:
                        if action == "restart":
                            self._start_new_game(self.current_weapon_key)
                            return
                        self.game_state = action

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == "playing":
                        self.game_state = "pause"
                    elif self.game_state == "pause":
                        self.game_state = "playing"


    def update(self, dt):
        if self.game_state != "playing":
            return

        self.survival_time += dt
        
        mouse_screen_pos = pygame.Vector2(pygame.mouse.get_pos())
        world_mouse_pos = mouse_screen_pos + self.camera.offset

        self.player.update(dt, world_mouse_pos)
        self.camera.update(self.player.pos)

        self.wave_manager.update(dt, self.player.pos)
        self.zombies.update(dt, self.player.pos, self.zombies)

        self.handle_collisions()

        if self.player.pending_level_up:
            self.player.pending_level_up = False
            self.current_upgrades = get_random_upgrades(self.player, 3)
            self.game_state = "level_up"
            print(self.player.weapon.upgrades_count, self.player.upgrades_count)

        if self.player.is_dead:
            self.game_state = "game_over"

    def draw(self):
        if self.game_state == "main_menu":
            self.main_menu.draw(self.screen)

        elif self.game_state == "weapon_select":
            self.weapon_select_menu.draw(self.screen)

        elif self.game_state in ("playing", "level_up", "pause", "game_over"):
            self.screen.fill(BLACK)
            self.tilemap.draw(self.screen, self.camera)
            self.objectmap.draw(self.screen, self.camera)

            for zombie in self.zombies:
                zombie.draw(self.screen, self.camera)

            self.player.draw(self.screen, self.camera)
            self.player_healthbar.max_value = self.player.max_hp
            self.player_healthbar.draw(self.screen, self.player.hp)
            self.player_staminabar.draw(self.screen, self.player.stamina)

            self.xp_bar.max_value = self.player.xp_to_next_level
            self.xp_bar.draw(self.screen, self.player.xp)
            level_label = self.hud_font.render(f"LEVEL {self.player.level}", True, WHITE)
            surface_rect = level_label.get_rect(center=(self.xp_bar.rect.centerx, self.xp_bar.rect.y - 14))
            self.screen.blit(level_label, surface_rect)

            self.player_stats_panel.draw(self.screen, [
                f"Level: {self.player.level}",
                f"Zombies killed: {self.player.zombies_killed}",
                f"survived waves: {max(0, self.wave_manager.wave_number - 1)}",
                f"Money: {self.player.money}",
                f"Speed: {int(self.player.speed)}",
                f"HP regen: {self.player.hp_regen_rate}/s",
                f"XP multiplier: {self.player.xp_multiplier}x",
            ])

            weapon = self.player.weapon

            #ammo_text = "RELOADING..." if weapon.is_reloading else f"Magazine: {weapon.ammo} / {weapon.magazine_size}"

            self.ammo_display.draw(self.screen, weapon.get_display_ammo(), weapon.magazine_size)

            self.weapon_stats_panel.draw(self.screen, [
                weapon.name,
                #ammo_text,
                f"Damaga: {weapon.damage}",
                f"Rire rate: {1 / weapon.cooldown:.1f}/s",
                f"Range: {weapon.range}",
                f"Penetration: {weapon.penetration}",
                f"Crit chance: {int(weapon.crit_chance * 100)}%",
                f"Crit multiplier: {weapon.crit_multiplier}x",
            ])

            if self.game_state == "level_up":
                self.level_up_menu.draw(self.screen, self.current_upgrades)

            if self.game_state == "pause":
                self.pause_menu.draw(self.screen)

            if self.game_state == "game_over":
                stats = {
                    "wave": max(0, self.wave_manager.wave_number - 1),
                    "time": self.format_time(self.survival_time),
                    "kills": self.player.zombies_killed,
                    "money": self.player.money,
                    "level": self.player.level
                }
                self.game_over_screen.draw(self.screen, stats)

        pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()