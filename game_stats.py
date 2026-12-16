class GameStats:
    """Oyunun statistikasını, can limitini, mükafatları və mərhələləri izləyir."""

    def __init__(self, ai_settings):
        self.ai_settings = ai_settings
        self.reset_stats()
        self.game_active = False
        self.high_score = 0

        self.current_prompt = ""
        self.correct_answer = ""
        self.cefr_level = "A1"
        self.stage_name = "Part 1: Word Definition"
        self.time_left = 20.0

        # Partlayış və uduzma məlumatları
        self.explosion_timer = 0
        self.explosion_pos = (0, 0)
        self.lost_message = ""
        self.revealed_answer = ""

        # Mükafat sistemi
        self.reward_timer = 0
        self.reward_title = ""
        self.rewards_earned = []

    def reset_stats(self):
        self.ships_left = self.ai_settings.ship_limit
        self.score = 0
        self.level = 1
        self.lost_message = ""
        self.revealed_answer = ""
        self.reward_timer = 0
        self.reward_title = ""
        self.rewards_earned = []
