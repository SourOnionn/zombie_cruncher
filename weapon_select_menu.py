import pygame 
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, REGULAR_PIXEL_FONT, BOLD_PIXEL_FONT

class WeaponSelectMenu:
    def __init__(self, weapon_data):
        self.weapon_keys = list(weapon_data.keys())
        self.weapon_data = weapon_data

        self.card_width = 220
        self.card_height = 280
        self.gap = 25

        self.title_font = pygame.font.Font(BOLD_PIXEL_FONT, 55)
        self.name_font = pygame.font.Font(BOLD_PIXEL_FONT, 34)
        self.stat_font = pygame.font.Font(REGULAR_PIXEL_FONT, 23)

        self.card_rects = self._build_layout()

    def _build_layout(self):
        count = len(self.weapon_keys)
        total_width = count * self.card_width + (count - 1) * self.gap
        start_x = (SCREEN_WIDTH - total_width) // 2
        y = (SCREEN_HEIGHT - self.card_height) // 2

        return [
            pygame.Rect(start_x + i * (self.card_width + self.gap), y, self.card_width, self.card_height)
            for i in range(count)
        ]

    def get_selected_weapon_key(self, mouse_pos):
        for key, rect in zip(self.weapon_keys, self.card_rects):
            if rect.collidepoint(mouse_pos):
                return key
        return None

    def draw(self, surface):
        surface.fill((20,20,20))

        title = self.title_font.render("SELECT YOUR WEAPON", True, WHITE)
        surface.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 80)))

        mouse_pos = pygame.mouse.get_pos()
        for key, rect in zip(self.weapon_keys, self.card_rects):
            stats = self.weapon_data[key]
            hovered = rect.collidepoint(mouse_pos)

            pygame.draw.rect(surface, (90,90,90) if hovered else (55,55,55), rect, border_radius=10)
            pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=10)

            name_surf = self.name_font.render(stats["name"], True, WHITE)
            surface.blit(name_surf, name_surf.get_rect(center=(rect.centerx, rect.y + 35)))

            lines = [
                f"Damage: {stats['damage']}",
                f"Fire Rate: {stats['fire_rate']}/s",
                f"Magazine size: {stats['magazine_size']}",
                f"Range: {stats['range']}",
            ]

            for i, line in enumerate(lines):
                line_surf = self.stat_font.render(line, True, (200,200,200))
                surface.blit(line_surf, line_surf.get_rect(center=(rect.centerx, rect.y + 90 + i * 24)))