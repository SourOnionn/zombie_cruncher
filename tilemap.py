import pygame
import random

from settings import TILE_SIZE

class TileMap:
    def __init__(self, tileset_path, map_data):

        self.tile_size = TILE_SIZE

        self.tileset = pygame.image.load(tileset_path).convert_alpha()
        self.map_data = map_data

        self.tiles = self._slice_tileset()

    def _slice_tileset(self):

        tiles = {}
        sheet_width, sheet_height = self.tileset.get_size()
        cols = sheet_width // self.tile_size
        rows = sheet_height // self.tile_size

        for row in range(rows):
            for col in range(cols):

                tile_surface = pygame.Surface(
                    (self.tile_size, self.tile_size), pygame.SRCALPHA
                )

                source_x = col * self.tile_size
                source_y = row * self.tile_size
                source_rect = pygame.Rect(source_x, source_y, self.tile_size, self.tile_size)

                tile_surface.blit(self.tileset, (0,0), source_rect)
                tiles[(col, row)] = tile_surface

        return tiles

    def fill_area(self, top, left, width, height, tile_options):

        for row in range(top, top + height):
            for col in range(left, left + width):
                self.map_data[row][col] = random.choice(tile_options)

    def stamp_patch(self, top, left, width, height, patch_set):

        for row in range(top, top + height):
            for col in range(left, left+ width):

                is_top = row == top
                is_left = col == left
                is_right = col == left + width - 1

                if is_top and is_left:
                    tile_key = "top_left"
                elif is_top and is_right:
                    tile_key = "top_right"
                elif is_top:
                    tile_key = "top"
                elif is_left:
                    tile_key = "left"
                elif is_right:
                    tile_key = "right"
                else:
                    tile_key = "center"

                if tile_key in patch_set:
                    self.map_data[row][col] = patch_set[tile_key]

    def place_prop(self, row, col, tile_id):

        self.map_data[row][col] = tile_id

    """def random_walk(self, start_col, start_row, steps, tile_options):

        row = start_row
        col = start_col

        for _ in range(steps):
            self.map_data[row][col] = random.choice(tile_options)

            row += random.choice(-1, 0, 1)
            col += random.choice(-1, 0, 1)"""

    def draw(self, surface):

        for row_index, row in enumerate(self.map_data):
            for col_index, tile_id in enumerate(row):
                if tile_id is None:
                    continue

                tile_image = self.tiles.get(tile_id)
                if tile_image is not None:
                    x = col_index * self.tile_size
                    y = row_index * self.tile_size
                    surface.blit(tile_image, (x, y))