import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, FONTS_DIR

class PauseMenu:
    def __init__(self):
        self.name_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Regular.ttf", 32)
        self.title_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Bold.ttf", 48)

        button_width, button_height, gap = 260, 55, 15

        start_y = SCREEN_HEIGHT // 2 - 110

        labels = [
                    ("playing", "RESUME"),
                    (None, "SETTINGS"),
                    ("restart", "RESTART"),
                    ("main_menu", "MAIN MENU"),
                    ("quit", "QUIT")
                ]

        self.buttons = []

        for i, (action, label) in enumerate(labels):
            rect = pygame.Rect(0, 0, button_width, button_height)
            rect.centerx = SCREEN_WIDTH // 2
            rect.y = start_y + i * (button_height + gap)
            self.buttons.append((action, label, rect))

    def get_selected_action(self, mouse_pos):
        for action, label, rect in self.buttons:
            if rect.collidepoint(mouse_pos):
                return action
        return None

    def draw(self, surface):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0,0,0, 180))
        surface.blit(overlay, (0,0))

        title = self.title_font.render("PAUSED", True, WHITE)
        surface.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, self.buttons[0][2].y - 60)))

        mouse_pos = pygame.mouse.get_pos()

        for action, label, rect in self.buttons:
            is_hovered = rect.collidepoint(mouse_pos)

            pygame.draw.rect(surface, (90, 90, 90) if is_hovered else (55, 55, 55), rect, border_radius=8)
            pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=8)

            text_surf = self.name_font.render(label, True, WHITE)
            surface.blit(text_surf, text_surf.get_rect(center=rect.center))


        