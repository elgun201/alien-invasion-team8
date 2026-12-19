import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Kosmik gəmidən atılan mərmiləri idarə edən sinif."""

    def __init__(self, ai_settings, screen, ship):
        super().__init__()
        self.screen = screen
        self.rect = pygame.Rect(
            0, 0, ai_settings.bullet_width, ai_settings.bullet_height
        )
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top
        self.y = float(self.rect.y)
        self.color = ai_settings.bullet_color
        self.speed = ai_settings.bullet_speed

    def update(self):
        """Mərmini yuxarı doğru hərəkət etdirir."""
        self.y -= self.speed
        self.rect.y = int(self.y)

    def draw_bullet(self):
        """Mərmini ekrana çəkir."""
        pygame.draw.rect(self.screen, self.color, self.rect, border_radius=5)
