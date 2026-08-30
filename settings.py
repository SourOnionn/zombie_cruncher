import pygame

pygame.init()

# Window 
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
AVAILABLE_RESOLUTIONS = [(1280, 720), (1600, 900), (1920, 1080)]

# Tile
TILE_SIZE = 32

# Assets
ASSETS_DIR = "assets"
TILESHEETS_DIR = f"{ASSETS_DIR}/TileSheets"
ANIMATIONS_DIR = f"{ASSETS_DIR}/AnimationSheets"
WEAPONS_DIR = f"{ANIMATIONS_DIR}/Weaonns_Sprites_32x32"
SPRITES_DIR = f"{ASSETS_DIR}/SpriteSheets"
PLAYER_DIR = f"{ANIMATIONS_DIR}/Player_Character_32x32"
ITEM_AND_BULLETS_DIR = f"{ASSETS_DIR}/SpriteSheets/items & bullets sprites(16x16).png"
ZOMBIE_DIR = f"{ANIMATIONS_DIR}/Zombie_Character_32x32/Zombie1"
DEATH_VARIANTS = [f"{ZOMBIE_DIR}/Zombie_Death_1.png", f"{ZOMBIE_DIR}/Zombie_Death_2.png"]
DATA_DIR = "data"
WEAPONS_CONFIG_PATH = f"{DATA_DIR}/weapons.json"
FONTS_DIR = f"{ASSETS_DIR}/font"
REGULAR_PIXEL_FONT = f"{FONTS_DIR}/PixelifySans-Regular.ttf"
BOLD_PIXEL_FONT = f"{FONTS_DIR}/PixelifySans-Bold.ttf"
SETTINGS_PATH = f"{DATA_DIR}/settings.json"

# Colors
BLACK = (0,0,0)
WHITE = (255,255,255)

# Player 
PLAYER_SCALE = 2

# Zombies
SEPARATION_RADIUS = 40
SEPARATION_WEIGHT = 0.6

# World
WORLD_COLS = 100
WORLD_ROWS = 100
WORLD_WIDTH = WORLD_COLS * TILE_SIZE
WORLD_HEIGHT = WORLD_ROWS * TILE_SIZE