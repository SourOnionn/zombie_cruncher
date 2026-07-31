import pygame
import random

from settings import TILE_SIZE, WORLD_WIDTH, WORLD_HEIGHT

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

    def mess_generation(self, tiles_to_replace, tiles_to_place, mess_chance):

        cols = len(self.map_data[0])
        rows = len(self.map_data)

        for row in range(rows):
            for col in range(cols):

                tile = self.map_data[row][col]

                if tile in tiles_to_replace:
                    if random.random() < mess_chance:
                        self.map_data[row][col] = random.choice(tiles_to_place)

    def random_walk(self, start_col, start_row, steps, tile_options):

        row = start_row
        col = start_col

        for _ in range(steps):
            self.map_data[row][col] = random.choice(tile_options)

            direction = [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]

            dx, dy = random.choice(direction)

            col += dx
            row += dy

            row = max(0, min(row, len(self.map_data) - 1))
            col = max(0, min(col, len(self.map_data[0]) - 1))

    def apply_edges(self, tile_type, patch_set):

        original = [row[:] for row in self.map_data]

        def tile_matches(row, col):
            if row < 0 or row >= len(original):
                return False
            if col < 0 or col >= len(original[0]):
                return False
            return original[row][col] == tile_type

        for row in range(len(original)):
            for col in range(len(original[0])):

                if original[row][col] != tile_type:
                    continue

                up = tile_matches(row - 1, col)
                left = tile_matches(row, col - 1)
                right = tile_matches(row, col + 1)

                if not up and not left:
                    tile_key = "top_left"
                elif not up and not right:
                    tile_key = "top_right"
                elif not up:
                    tile_key = "top"
                elif not left:
                    tile_key = "left"
                elif not right:
                    tile_key = "right"
                else:
                    tile_key = "center"

                if tile_key in patch_set:
                    self.map_data[row][col] = patch_set[tile_key]

    def draw(self, surface, camera):
        start_col, start_row, end_col, end_row = camera.get_visible_tile_range(self.tile_size)

        start_col = max(0, start_col)
        start_row = max(0, start_row)
        end_col = min(len(self.map_data[0]), end_col)
        end_row = min(len(self.map_data), end_row)

        for row_index in range(start_row, end_row):
            for col_index in range(start_col, end_col):
                tile_id = self.map_data[row_index][col_index]
                if tile_id is None:
                    continue

                tile_image = self.tiles.get(tile_id)
                if tile_image is not None:
                   world_pos = pygame.Vector2(col_index * self.tile_size, row_index * self.tile_size)
                   surface.blit(tile_image, camera.apply(world_pos))

class ObjectMap:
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

    def mess_generation(self, tiles_to_replace, object_to_place, mess_chance, tiles_map):

        sheet_width, sheet_height = self.tileset.get_size()
        cols = sheet_width // self.tile_size
        rows = sheet_height // self.tile_size

        for row in range(rows):
            for col in range(cols):

                tile = tiles_map.map_data[row][col]

                for tile_types in tiles_to_replace:
                    if tile in tile_types:
                        if random.random() < mess_chance:
                            self.map_data[row][col] = object_to_place

    def draw(self, surface, camera):
            start_col, start_row, end_col, end_row = camera.get_visible_tile_range(self.tile_size)
    
            start_col = max(0, start_col)
            start_row = max(0, start_row)
            end_col = min(len(self.map_data[0]), end_col)
            end_row = min(len(self.map_data), end_row)
    
            for row_index in range(start_row, end_row):
                for col_index in range(start_col, end_col):
                    object_id = self.map_data[row_index][col_index]
                    if object_id is None:
                        continue
    
                    object_image = self.tiles.get(object_id)
                    if object_image is not None:
                        world_pos = pygame.Vector2(col_index * self.tile_size, row_index * self.tile_size)
                        surface.blit(object_image, camera.apply(world_pos))