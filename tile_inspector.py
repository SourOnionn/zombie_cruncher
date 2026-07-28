import pygame
from settings import TILE_SIZE, TILESHEETS_DIR

pygame.init()

SCALE = 3

tileset_path = f"{TILESHEETS_DIR}/Wasteland_Tileset_32x32.png"
raw_tileset = pygame.image.load(tileset_path)

sheet_w, sheet_h = raw_tileset.get_size()
cols = sheet_w // TILE_SIZE
rows = sheet_h // TILE_SIZE

scaled_tileset = pygame.transform.scale(raw_tileset, (sheet_w * SCALE, sheet_h * SCALE))

screen = pygame.display.set_mode(((sheet_w * SCALE, sheet_h * SCALE)))
pygame.display.set_caption("Tile inspector - Wasteland")

tileset = pygame.image.load(tileset_path).convert_alpha()

font = pygame.font.SysFont("Arial", 10)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))
    screen.blit(scaled_tileset, (0, 0))

    tile_px = TILE_SIZE * SCALE
    for row in range(rows):
        for col in range(cols):
            x = col * tile_px
            y = row * tile_px
            pygame.draw.rect(screen, (255, 0, 0), (x, y, tile_px, tile_px), 1)
            label = font.render(f"{col},{row}", True, (255, 255, 0))
            screen.blit(label, (x + 2, y + 2))

    pygame.display.flip()

pygame.quit()