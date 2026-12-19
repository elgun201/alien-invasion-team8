import pygame.font


class Scoreboard:
    """Xal, rekord xal, səviyyə, taymer, mükafat və can göstəriciləri."""

    def __init__(self, ai_settings, screen, stats):
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.stats = stats

        self.text_color = (140, 20, 75)
        self.font = pygame.font.SysFont("arial", 18, bold=True)

    def draw_heart(self, x, y):
        pygame.draw.circle(self.screen, (255, 45, 115), (x - 6, y), 7)
        pygame.draw.circle(self.screen, (255, 45, 115), (x + 6, y), 7)
        pygame.draw.polygon(
            self.screen, (255, 45, 115),
            [(x - 13, y + 2), (x + 13, y + 2), (x, y + 16)]
        )

    def check_high_score(self):
        """Yeni rekord xal əldə edildikdə high_score dəyərini yeniləyir."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score

    def show_score(self):
        self.check_high_score()
        panel_rect = pygame.Rect(0, 0, self.screen_rect.width, 65)
        pygame.draw.rect(self.screen, (255, 205, 225), panel_rect)
        pygame.draw.line(self.screen, (255, 130, 180), (0, 65), (self.screen_rect.width, 65), 3)

        # Sol: Qalan canlar (3 ürək)
        for i in range(self.stats.ships_left):
            self.draw_heart(30 + i * 30, 30)

        # Mərkəz: Mərhələ, CEFR Səviyyəsi və Taymer
        timer_color = (220, 20, 60) if self.stats.time_left <= 5 else self.text_color
        info_text = f"{self.stats.stage_name} ({self.stats.cefr_level}) | Time: {int(self.stats.time_left)}s"
        info_surf = self.font.render(info_text, True, timer_color)
        self.screen.blit(info_surf, info_surf.get_rect(center=(self.screen_rect.centerx - 20, 32)))

        # Sağ: Səviyyə, Mükafat, Xal və Rekord
        score_text = f"Lvl {self.stats.level} ({self.stats.task_index + 1}/{self.stats.total_tasks}) | Score: {self.stats.score} | Best: {self.stats.high_score}"
        score_surf = self.font.render(score_text, True, self.text_color)
        self.screen.blit(score_surf, score_surf.get_rect(right=self.screen_rect.right - 16, centery=32))
