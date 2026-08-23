import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, FONTS_DIR

class LevelUpMenu:
    def __init__(self):
        self.card_width = 260
        self.card_height = 320
        self.gap = 30

        self.title_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Regular.ttf", 40)
        self.name_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Regular.ttf", 22)
        self.desc_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Regular.ttf", 16)

        self.total_width = self.card_width * 3 + self.gap * 2
        self.start_x = (SCREEN_WIDTH - self.total_width) // 2
        self.y = (SCREEN_HEIGHT - self.card_height) // 2

        self.cards_rects = [
            pygame.Rect(self.start_x + i *  (self.card_width + self.gap), self.y, self.card_width, self.card_height)
            for i in range(3)
        ]

    def get_selected_index(self, mouse_pos):
        for i, rect in enumerate(self.cards_rects):
            if rect.collidepoint(mouse_pos):
                return i
        return None

    def draw(self, surface, upgrades):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0,0,0, 180))
        surface.blit(overlay, (0,0))

        title = self.title_font.render("LEVEL UP!", True, WHITE)
        surface.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, self.y - 50)))

        mouse_pos = pygame.mouse.get_pos()

        for i, upgrade in enumerate(upgrades):
            rect = self.cards_rects[i]
            is_hovered = rect.collidepoint(mouse_pos)

            pygame.draw.rect(surface, (90, 90, 90) if is_hovered else (55, 55, 55), rect, border_radius=10)
            pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=10)

            name_surface = self.name_font.render(upgrade["name"], True, WHITE)
            surface.blit(name_surface, name_surface.get_rect(center=(rect.centerx, rect.y + 50)))

            desc_surface = self.desc_font.render(upgrade["description"], True, (200, 200, 200))
            surface.blit(desc_surface, desc_surface.get_rect(center=(rect.centerx, rect.y + 100)))