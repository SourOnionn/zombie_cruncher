import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, WHITE, REGULAR_PIXEL_FONT, BOLD_PIXEL_FONT

class MainMenu:
    def __init__(self):
        self.title_font = pygame.font.Font(f"{BOLD_PIXEL_FONT}", 64)
        self.button_font = pygame.font.Font(f"{REGULAR_PIXEL_FONT}", 28)

        button_width, button_height, gap = 280, 60, 20
        start_y = SCREEN_HEIGHT // 2 - 40

        labels = [("start", "START"), ("settings", "SETTINGS"), ("credits", "CREDITS"), ("quit", "QUIT")]

        self.buttons = []

        for i, (action, label) in enumerate(labels):
            rect = pygame.Rect(0, 0, button_width, button_height)
            rect.centerx = SCREEN_WIDTH // 2
            rect.y = start_y + i * (button_height + gap)
            self.buttons.append((action, label, rect))

    def get_clicked_action(self, mouse_pos):
        for action, label, rect in self.buttons:
            if rect.collidepoint(mouse_pos):
                return action
        return None

    def draw(self, surface):
        surface.fill(BLACK)

        title = self.title_font.render("ZOMBIE CRUNCHER", True, (200, 60, 60))
        surface.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)))

        mouse_pos = pygame.mouse.get_pos()
        for action, label, rect in self.buttons:
            hovered = rect.collidepoint(mouse_pos)
            color = (90,90,90) if hovered else (55,55,55)

            pygame.draw.rect(surface, color, rect, border_radius=8)
            pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=8)

            text_surf = self.button_font.render(label, True, WHITE)
            surface.blit(text_surf, text_surf.get_rect(center=rect.center))