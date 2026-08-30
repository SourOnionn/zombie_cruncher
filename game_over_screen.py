import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, FONTS_DIR

class GameOverScreen:
    def __init__(self):
        self.title_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Bold.ttf", 56)
        self.stat_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Regular.ttf", 22)
        self.button_font = pygame.font.Font(f"{FONTS_DIR}/PixelifySans-Regular.ttf", 24)

        button_width, button_height, gap = 260, 55, 15
        start_y = SCREEN_HEIGHT // 2 + 130

        labels = [("restart", "RESTART"), ("main_menu", "MAIN_MENU")]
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

    def draw(self, surface, stats):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))

        title = self.title_font.render("YOU DIED", True, (230, 90, 80))
        surface.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 160)))

        lines = [
            f"Survived waves: {stats['wave']}",
            f"Playtime: {stats['time']}",
            f"Zombies killed: {stats['kills']}",
            f"Cash: {stats['money']}",
            f"Level: {stats['level']}"
        ]

        for i, line in enumerate(lines):
            text_surf = self.stat_font.render(line, True, WHITE)
            surface.blit(text_surf, text_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80 + i * 32)))

        mouse_pos = pygame.mouse.get_pos()

        for action, label, rect in self.buttons:
            is_hovered = rect.collidepoint(mouse_pos)

            pygame.draw.rect(surface, (90,90,90) if is_hovered else (55,55,55), rect, border_radius=8)
            pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=8)

            text_surf = self.button_font.render(label, True, WHITE)
            surface.blit(text_surf, text_surf.get_rect(center=(rect.center)))