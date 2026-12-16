import pygame


class Ship:
    """Oyunçunun idarə etdiyi çəhrayı kosmik gəmi."""

    def __init__(self, ai_settings, screen):
        self.screen = screen
        self.ai_settings = ai_settings
        self.screen_rect = screen.get_rect()

        self.width = 72
        self.height = 62
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.center_ship()

        self.moving_right = False
        self.moving_left = False
        self.font = pygame.font.SysFont("arial", 18, bold=True)

    def center_ship(self):
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom - 20
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self):
        """Gəmi sağa-sola idarə olunur və avtomatik yuxarı doğru hərəkət edir."""
        if self.moving_right and self.rect.right < self.screen_rect.right - 12:
            self.x += self.ai_settings.ship_horizontal_speed
        if self.moving_left and self.rect.left > 12:
            self.x -= self.ai_settings.ship_horizontal_speed

        # Gəmi yuxarı doğru üzür
        if self.rect.top > 85:
            self.y -= self.ai_settings.ship_upward_speed

        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def blitme(self, prompt_text=""):
        cx, cy = self.rect.centerx, self.rect.centery

        # Qanadlar
        pygame.draw.polygon(
            self.screen, (255, 130, 175),
            [(cx - 36, cy + 20), (cx + 36, cy + 20), (cx, cy - 16)]
        )
        # Gövdə
        pygame.draw.ellipse(
            self.screen, (235, 64, 122),
            (cx - 19, cy - 28, 38, 54)
        )
        # Pəncərə
        pygame.draw.circle(self.screen, (255, 255, 255), (cx, cy - 8), 10)
        pygame.draw.circle(self.screen, (173, 216, 230), (cx, cy - 8), 7)

        # Minnoş pişik qulaqları
        pygame.draw.polygon(
            self.screen, (235, 64, 122),
            [(cx - 15, cy - 20), (cx - 6, cy - 24), (cx - 13, cy - 36)]
        )
        pygame.draw.polygon(
            self.screen, (235, 64, 122),
            [(cx + 15, cy - 20), (cx + 6, cy - 24), (cx + 13, cy - 36)]
        )

        # Gəminin üstündə Definition / Cümlə qutusu
        if prompt_text:
            text_surf = self.font.render(prompt_text, True, (110, 20, 60))
            box_w = max(250, text_surf.get_width() + 30)
            box_h = 38
            box_rect = pygame.Rect(0, 0, box_w, box_h)
            box_rect.centerx = cx
            box_rect.bottom = self.rect.top - 10

            if box_rect.left < 10:
                box_rect.left = 10
            if box_rect.right > self.screen_rect.right - 10:
                box_rect.right = self.screen_rect.right - 10

            pygame.draw.rect(self.screen, (255, 255, 255), box_rect, border_radius=15)
            pygame.draw.rect(self.screen, (255, 105, 165), box_rect, 3, border_radius=15)
            self.screen.blit(text_surf, text_surf.get_rect(center=box_rect.center))
