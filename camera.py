import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE, WORLD_COLS, WORLD_ROWS

class Camera:
    def __init__(self):
        self.offset = pygame.Vector2()
        self.world_size = pygame.Vector2(WORLD_COLS * TILE_SIZE, WORLD_ROWS * TILE_SIZE)
        self.screen_size = pygame.Vector2(SCREEN_WIDTH, SCREEN_HEIGHT)

    def update(self, target_pos):
        self.offset = target_pos - self.screen_size / 2

        self.offset.x = max(0, min(self.offset.x, self.world_size.x - self.screen_size.x))
        self.offset.y = max(0, min(self.offset.y, self.world_size.y - self.screen_size.y))

    def apply(self, world_pos):
        return world_pos - self.offset

    def get_visible_tile_range(self, tile_size):
        start_col = self.offset.x // tile_size
        start_row = self.offset.y // tile_size 

        end_col = (self.offset.x + self.screen_size.x) // tile_size + 1
        end_row = (self.offset.y + self.screen_size.y) // tile_size + 1

        return int(start_col), int(start_row), int(end_col), int(end_row)
