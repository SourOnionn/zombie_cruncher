import pygame

from settings import WHITE, REGULAR_PIXEL_FONT, SCREEN_WIDTH, SCREEN_HEIGHT

class Bar:
    def __init__(self, x, y, width, height, max_value, get_color, show_text=True):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_value = max_value
        self.get_color = get_color
        self.show_text = show_text
        self.font = pygame.font.Font(f"{REGULAR_PIXEL_FONT}", 16)

    def draw(self, surface, current_value):
        current_value = max(0, min(current_value, self.max_value))
        ratio = current_value / self.max_value if self.max_value > 0 else 0
        fill_width = int(self.rect.width * ratio)

        pygame.draw.rect(surface, (40, 40, 40), self.rect)

        fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
        pygame.draw.rect(surface, self.get_color(ratio), fill_rect)

        pygame.draw.rect(surface, WHITE, self.rect, width=2)

        if self.show_text:
            text = f"{int(current_value)} / {self.max_value}"
            text_surface = self.font.render(text, True, WHITE)
            text_rect = text_surface.get_rect(center=self.rect.center)
            surface.blit(text_surface, text_rect)

def health_color(ratio):
    red = int(255 * (1 - ratio))
    green = int(255 * ratio)
    return (red, green, 0)

def stamina_color(ratio):
    return (70, 160, 255)

class StatsPanel:
    def __init__(self, x, y, width, line_height=22, padding=10, opacity=170):
        self.x = x
        self.y = y
        self.width = width
        self.line_height = line_height
        self.padding = padding
        self.opacity = opacity
        self.font = pygame.font.Font(f"{REGULAR_PIXEL_FONT}", 15)

    def get_height(self, line_count):
        return self.padding * 2 + line_count * self.line_height

    def draw(self, surface, lines):
        height = self.get_height(len(lines))

        panel_surface = pygame.Surface((self.width, height), pygame.SRCALPHA)
        #panel_surface.fill((0, 0, 0, self.opacity))
        surface.blit(panel_surface, (self.x, self.y))

        for i, line in enumerate(lines):
            text_surface = self.font.render(line, True, (190, 190, 180, self.opacity))
            surface.blit(text_surface, (self.x + self.padding, self.y + self.padding + i * self.line_height))

class AmmoDisplay:
    def __init__(self, icon_path, icon_size=(16, 16), icon_row=5, icon_col=3, scale=2, spacing=4):
        sheet = pygame.image.load(icon_path).convert_alpha()

        frame = pygame.Surface(icon_size, pygame.SRCALPHA)
        source_rect = pygame.Rect(icon_col * icon_size[0], icon_row * icon_size[1], icon_size[0], icon_size[1])
        frame.blit(sheet, (0, 0), source_rect)

        if scale != 1:
            frame = pygame.transform.scale(frame, (icon_size[0] * scale, icon_size[1] * scale))

        self.filled_icon = frame

        self.empty_icon = frame.copy()
        self.empty_icon.fill((70,70,70,255), special_flags=pygame.BLEND_RGBA_MULT)

        self.spacing = spacing

    def draw(self, surface, current_ammo, max_ammo):
        icon_w = self.filled_icon.get_width()
        icon_h = self.filled_icon.get_height()

        total_width = max_ammo * icon_w + (max_ammo - 1) * self.spacing
        start_x = SCREEN_WIDTH - 20 - total_width
        y = SCREEN_HEIGHT - 20 - icon_h

        for i in range(max_ammo):
            icon = self.filled_icon if i < current_ammo else self.empty_icon
            x = start_x + i * (icon_w + self.spacing)
            surface.blit(icon, (x, y))

