import pygame
import sys
import random

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BLACK, TILE_SIZE, TILESHEETS_DIR, WORLD_COLS, WORLD_ROWS, WORLD_WIDTH, WORLD_HEIGHT
from tiles_config import GROUND_CLEAN, GROUND_FLAT, DIRTY_FILL, SAND_FILL, PROPS, DIRTY_MESS
from map import TileMap, ObjectMap
from player import Player
from camera import Camera
from zombie import Zombie

class Game:
    def __init__(self):

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Zombie Cruncher")

        self.clock = pygame.time.Clock()

        self.running = True

        self.tilemap = self._create_test_map()
        self.objectmap = self._create_test_object_map()
        self.player = Player(WORLD_WIDTH // 2, WORLD_HEIGHT // 2)
        self.camera = Camera()
        self.zombies = pygame.sprite.Group()

        for zombie in self._create_test_zombies():
            self.zombies.add(zombie)

    def handle_collisions(self):

        hits = pygame.sprite.groupcollide(self.player.weapon.bullets, self.zombies, False, False)

        for bullet, hit_zombies in hits.items():
            for zombie in hit_zombies:
                if bullet.penetration <= 0:
                    break
                zombie.take_damage(bullet.damage)
                bullet.penetration -= 1
            if bullet.penetration <= 0:
                bullet.kill()

        colliding_zombie = pygame.sprite.spritecollideany(self.player, self.zombies)
        if colliding_zombie is not None:
            self.player.take_damage(colliding_zombie.damage)
            # kill player if hp <= 0

    def _create_test_zombies(self):
        zombies = []
        for _ in range(8):
            x = random.randint(0, WORLD_WIDTH)
            y = random.randint(0, WORLD_HEIGHT)
            zombies.append(Zombie(x, y))
        return zombies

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

    def update(self, dt):
        mouse_screen_pos = pygame.Vector2(pygame.mouse.get_pos())
        world_mouse_pos = mouse_screen_pos + self.camera.offset
        self.player.update(dt, world_mouse_pos)
        self.camera.update(self.player.pos)

        self.zombies.update(dt, self.player.pos)

        self.handle_collisions()

    def draw(self):

        self.screen.fill(BLACK)
        self.tilemap.draw(self.screen, self.camera)
        self.objectmap.draw(self.screen, self.camera)

        for zombie in self.zombies:
            zombie.draw(self.screen, self.camera)

        self.player.draw(self.screen, self.camera)
        pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()