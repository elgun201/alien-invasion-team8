import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Yuxarıda üzən söz variantlarını təmsil edən sinif."""

    def __init__(self, ai_settings, screen, word="", is_correct=False):
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings
        self.word = word
        self.is_correct = is_correct

        self.rect = pygame.Rect(0, 0, 185, 64)
        self.x = float(self.rect.x)
        self.direction = 1
        self.font = pygame.font.SysFont("arial", 22, bold=True)

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right - 15:
            return True
        elif self.rect.left <= 15:
            return True
        return False

    def update(self):
        self.x += (self.ai_settings.alien_speed_factor * 0.55) * self.direction
        self.rect.x = int(self.x)

    def draw_alien(self):
        shadow_rect = self.rect.move(0, 4)
        pygame.draw.rect(self.screen, (235, 140, 180), shadow_rect, border_radius=22)

        pygame.draw.rect(self.screen, (255, 255, 255), self.rect, border_radius=22)
        pygame.draw.rect(self.screen, (255, 105, 165), self.rect, 3, border_radius=22)

        # Minnoş gözlər
        pygame.draw.circle(self.screen, (255, 105, 165), (self.rect.left + 18, self.rect.top + 14), 3)
        pygame.draw.circle(self.screen, (255, 105, 165), (self.rect.right - 18, self.rect.top + 14), 3)

        text_surf = self.font.render(self.word, True, (130, 20, 70))
        self.screen.blit(text_surf, text_surf.get_rect(center=self.rect.center))
