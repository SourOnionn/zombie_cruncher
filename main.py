import pygame
import sys

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BLACK, TILE_SIZE, TILESHEETS_DIR
from tiles_config import GROUND_CLEAN, GROUND_FLAT, DIRTY_FILL, SAND_FILL, PROPS
from tilemap import TileMap

class Game:
    def __init__(self):

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Zombie Cruncher")

        self.clock = pygame.time.Clock()

        self.running = True

        self.tilemap = self._create_test_map()

    def _create_test_map(self):
        cols = SCREEN_WIDTH // TILE_SIZE
        rows = SCREEN_HEIGHT // TILE_SIZE + 1

        map_data = [[None for _ in range(cols)] for _ in range(rows)]

        tileset_path = f"{TILESHEETS_DIR}/Wasteland_Tileset_32x32.png"
        tilemap = TileMap(tileset_path, map_data)

        tilemap.fill_area(0, 0, cols, rows, DIRTY_FILL)

        tilemap.fill_area(2, 2, 6, 5, SAND_FILL)

        tilemap.stamp_patch(top=8, left= 10, width=10, height=6, patch_set=GROUND_CLEAN)

        tilemap.place_prop(row=9, col=12, tile_id=PROPS["wood"])
        tilemap.place_prop(row=9, col=15, tile_id=PROPS["broken_sign"])

        return tilemap

    def run(self):

        while self.running:
            self.handle_events()
            self.update()
            self.draw()

            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

    def handle_events(self):

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        pass

    def draw(self):

        self.screen.fill(BLACK)
        self.tilemap.draw(self.screen)
        pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()