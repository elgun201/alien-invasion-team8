class GameStats:
    """Oyunun statistikasını, can limitini, mükafatları və mərhələləri izləyir."""

    def __init__(self, ai_settings):
        self.ai_settings = ai_settings
        self.reset_stats()
        self.game_active = False
        self.high_score = 0

        self.current_prompt = ""
        self.correct_answer = ""
        self.current_options = []
        self.cefr_level = "A2"
        self.stage_name = "Level 1: A2 Definitions"
        self.time_left = 15.0
        self.total_tasks = 2

        # Partlayış, sınan ürək və qalibiyyət ürəkləri animasiyası
        self.explosion_timer = 0
        self.explosion_pos = (0, 0)
        self.broken_heart_timer = 0
        self.win_hearts = []
        self.end_title = ""
        self.revealed_answer = ""

        # Mükafat sistemi
        self.reward_timer = 0
        self.reward_title = ""
        self.rewards_earned = []

    def reset_stats(self):
        """Oyun başladıqda və ya sıfırlandıqda statistikaları ilkin qiymətə qaytarır."""
        self.ships_left = self.ai_settings.ship_limit
        self.score = 0
        self.level = 1
        self.task_index = 0
        self.total_tasks = 2
        self.active_level_tasks = []
        self.end_title = ""
        self.revealed_answer = ""
        self.reward_timer = 0
        self.reward_title = ""
        self.rewards_earned = []
        self.broken_heart_timer = 0
        self.win_hearts = []
