class Settings:
    """Oyunun bütün parametrlərini və çəhrayı dizayn rənglərini saxlayan sinif."""

    def __init__(self):
        self.screen_width = 1000
        self.screen_height = 700
        self.bg_color = (255, 226, 238)  # Açıq pastel çəhrayı arxa fon

        # Rəng palitrası
        self.pink_dark = (219, 68, 128)
        self.pink_border = (255, 105, 165)
        self.text_color = (110, 20, 60)

        # Gəmi parametrləri
        self.ship_limit = 3
        self.ship_horizontal_speed = 7.0
        self.ship_upward_speed = 0.7

        # Unit test uyğunluğu üçün saxlanılan parametrlər
        self.bullet_speed = 10.0
        self.bullet_width = 8
        self.bullet_height = 16
        self.bullet_color = (255, 20, 147)

        self.speedup_scale = 1.15
        self.score_scale = 1.5
        self.alien_speed_factor = 1.0

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_upward_speed = 0.7
        self.alien_speed_factor = 1.0
        self.alien_points = 100
        self.level_time_limit = 20

    def increase_speed(self):
        self.ship_upward_speed *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
