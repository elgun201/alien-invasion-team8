import sys
import random
import math
import pygame
from alien import Alien

# 1-ci Hissə: A1-dən çətinləşən Definition bazası (20 sn)
DEFINITION_QUESTIONS = [
    {"level": "A1", "prompt": "A red or green sweet fruit", "correct": "Apple", "options": ["Apple", "Table", "Chair", "Cloud"]},
    {"level": "A1", "prompt": "An animal that barks", "correct": "Dog", "options": ["Cat", "Dog", "Bird", "Fish"]},
    {"level": "A2", "prompt": "A place where you borrow books", "correct": "Library", "options": ["Bakery", "Library", "Airport", "Cinema"]},
    {"level": "B1", "prompt": "Feeling very happy and enthusiastic", "correct": "Excited", "options": ["Bored", "Excited", "Sleepy", "Angry"]},
]

# 2-ci Hissə: Cümlə tamamlama bazası (30 sn + səviyyə ilə artan vaxt)
SENTENCE_QUESTIONS = [
    {"level": "A2", "prompt": "She ___ to school every morning.", "correct": "goes", "options": ["go", "goes", "going", "gone"]},
    {"level": "B1", "prompt": "If it rains tomorrow, we ___ at home.", "correct": "will stay", "options": ["stayed", "will stay", "staying", "has stayed"]},
    {"level": "B2", "prompt": "Despite ___ tired, she finished her work.", "correct": "being", "options": ["be", "being", "to be", "been"]},
    {"level": "C1", "prompt": "Had I known earlier, I ___ differently.", "correct": "would have acted", "options": ["will act", "would have acted", "acted", "am acting"]},
]

# Səviyyə keçdikdə verilən mükafatlar
REWARDS_LIST = [
    "Pink Star Medal (+50 Bonus)",
    "Sweet Crown Badge (+100 Bonus)",
    "Crystal Heart Trophy (+150 Bonus)",
    "Golden Butterfly Wing (+200 Bonus)",
    "Rainbow Unicorn Gem (+250 Bonus)",
]

# Arxa fonda tərpənən şirin obyektlər (buludlar, ürəklər, ulduzlar)
BG_ELEMENTS = [
    {"type": "cloud", "x": 120.0, "y": 170.0, "r": 28, "speed": 0.35},
    {"type": "cloud", "x": 520.0, "y": 290.0, "r": 34, "speed": 0.25},
    {"type": "cloud", "x": 850.0, "y": 460.0, "r": 26, "speed": 0.40},
    {"type": "cloud", "x": 240.0, "y": 540.0, "r": 30, "speed": 0.30},
    {"type": "heart", "x": 180.0, "y": 350.0, "r": 8, "speed": 0.55},
    {"type": "heart", "x": 740.0, "y": 220.0, "r": 9, "speed": 0.50},
    {"type": "heart", "x": 630.0, "y": 580.0, "r": 7, "speed": 0.60},
    {"type": "star", "x": 380.0, "y": 210.0, "r": 5, "speed": 0.45},
    {"type": "star", "x": 910.0, "y": 310.0, "r": 6, "speed": 0.48},
    {"type": "star", "x": 95.0, "y": 490.0, "r": 5, "speed": 0.52},
]


def update_background(ai_settings):
    """Arxa fondakı bulud, ürək və ulduzları davamlı tərpədir."""
    for item in BG_ELEMENTS:
        item["x"] += item["speed"]
        if item["x"] > ai_settings.screen_width + 50:
            item["x"] = -50


def load_round(ai_settings, screen, stats, ship, aliens):
    """Cari səviyyəyə uyğun sualı, vaxtı və söz variantlarını yükləyir."""
    aliens.empty()
    ship.center_ship()

    # 1-ci və 2-ci səviyyə: Definition (20 sn)
    if stats.level <= 2:
        stats.stage_name = "Part 1: Word Definition"
        q_data = DEFINITION_QUESTIONS[stats.level - 1]
        stats.time_left = 20.0
    # 3-cü və 4-cü səviyyə: Cümlə tamamlama (30 sn, səviyyə artdıqca +5 sn)
    elif stats.level <= 4:
        stats.stage_name = "Part 2: Sentence Completion"
        q_data = SENTENCE_QUESTIONS[stats.level - 3]
        stats.time_left = 30.0 + (stats.level - 3) * 5.0
    # 5+ səviyyə: Qarışıq çətin mərhələ (35 sn + səviyyəyə görə artır)
    else:
        stats.stage_name = "Part 3: Master Challenge"
        pool = DEFINITION_QUESTIONS + SENTENCE_QUESTIONS
        q_data = random.choice(pool)
        stats.time_left = 35.0 + (stats.level - 5) * 4.0

    stats.cefr_level = q_data["level"]
    stats.current_prompt = q_data["prompt"]
    stats.correct_answer = q_data["correct"]

    options = list(q_data["options"])
    random.shuffle(options)

    spacing = ai_settings.screen_width // (len(options) + 1)
    for idx, word in enumerate(options):
        alien = Alien(ai_settings, screen, word=word, is_correct=(word == stats.correct_answer))
        alien.x = float(spacing * (idx + 1) - alien.rect.width // 2)
        alien.rect.x = int(alien.x)
        alien.rect.y = 95
        aliens.add(alien)


def check_events(ai_settings, screen, stats, play_button, ship, aliens):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                ship.moving_right = True
            elif event.key == pygame.K_LEFT:
                ship.moving_left = True
            elif event.key == pygame.K_q:
                sys.exit()
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                ship.moving_right = False
            elif event.key == pygame.K_LEFT:
                ship.moving_left = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if not stats.game_active and play_button.rect.collidepoint(mouse_x, mouse_y):
                ai_settings.initialize_dynamic_settings()
                stats.reset_stats()
                stats.game_active = True
                load_round(ai_settings, screen, stats, ship, aliens)


def grant_level_reward(stats):
    """Səviyyəni keçəndə oyunçuya mükafat və bonus xal verir."""
    reward_idx = (stats.level - 2) % len(REWARDS_LIST)
    reward_name = REWARDS_LIST[reward_idx]
    bonus = 50 * (reward_idx + 1)
    stats.score += bonus
    stats.rewards_earned.append(reward_name)
    stats.reward_title = f"REWARD UNLOCKED: {reward_name}"
    stats.reward_timer = 140


def handle_wrong_choice(ai_settings, screen, stats, ship, aliens):
    """Səhv sözdə 1 can çıxır; 3 can bitəndə gəmi partlayır və YOU LOST yazılır."""
    stats.ships_left -= 1
    if stats.ships_left > 0:
        load_round(ai_settings, screen, stats, ship, aliens)
    else:
        stats.explosion_pos = ship.rect.center
        stats.explosion_timer = 160
        stats.lost_message = "YOU LOST!"
        stats.revealed_answer = f"Correct answer: {stats.correct_answer}"
        stats.game_active = False


def update_game(ai_settings, screen, stats, ship, aliens, dt):
    update_background(ai_settings)

    if stats.reward_timer > 0:
        stats.reward_timer -= 1

    if not stats.game_active:
        if stats.explosion_timer > 0:
            stats.explosion_timer -= 1
        return

    stats.time_left -= dt
    if stats.time_left <= 0:
        handle_wrong_choice(ai_settings, screen, stats, ship, aliens)
        return

    ship.update()

    change_dir = any(alien.check_edges() for alien in aliens.sprites())
    for alien in aliens.sprites():
        if change_dir:
            alien.direction *= -1
        alien.update()

    hit_alien = pygame.sprite.spritecollideany(ship, aliens)
    if hit_alien:
        if hit_alien.is_correct:
            stats.score += ai_settings.alien_points
            stats.level += 1
            ai_settings.increase_speed()
            grant_level_reward(stats)
            load_round(ai_settings, screen, stats, ship, aliens)
        else:
            handle_wrong_choice(ai_settings, screen, stats, ship, aliens)


def draw_cute_background(screen, ai_settings):
    """Tərpənən çəhrayı buludlar, ürəklər və ulduzlar çəkir."""
    screen.fill(ai_settings.bg_color)

    for item in BG_ELEMENTS:
        x, y, r = int(item["x"]), int(item["y"]), item["r"]
        if item["type"] == "cloud":
            pygame.draw.circle(screen, (255, 208, 226), (x, y), r)
            pygame.draw.circle(screen, (255, 208, 226), (x + r - 6, y + 5), int(r * 0.75))
            pygame.draw.circle(screen, (255, 208, 226), (x - r + 6, y + 5), int(r * 0.75))
        elif item["type"] == "heart":
            pygame.draw.circle(screen, (255, 160, 198), (x - 5, y), 6)
            pygame.draw.circle(screen, (255, 160, 198), (x + 5, y), 6)
            pygame.draw.polygon(screen, (255, 160, 198), [(x - 11, y + 2), (x + 11, y + 2), (x, y + 14)])
        elif item["type"] == "star":
            pygame.draw.circle(screen, (255, 140, 190), (x, y), r)


def draw_explosion(screen, pos):
    """3 can bitdikdə partlayış effekti."""
    cx, cy = pos
    colors = [(255, 20, 147), (255, 105, 180), (255, 182, 193), (255, 215, 0)]
    for i in range(18):
        angle = (2 * math.pi / 18) * i
        dist = 38 + (i % 3) * 20
        px = int(cx + math.cos(angle) * dist)
        py = int(cy + math.sin(angle) * dist)
        pygame.draw.circle(screen, colors[i % len(colors)], (px, py), 15 - (i % 4) * 2)


def update_screen(ai_settings, screen, stats, sb, ship, aliens, play_button):
    draw_cute_background(screen, ai_settings)

    for alien in aliens.sprites():
        alien.draw_alien()

    if stats.game_active:
        ship.blitme(stats.current_prompt)

        if stats.reward_timer > 0 and stats.reward_title:
            r_font = pygame.font.SysFont("arial", 22, bold=True)
            r_surf = r_font.render(stats.reward_title, True, (180, 20, 90))
            r_rect = r_surf.get_rect(center=(ai_settings.screen_width // 2, 190))
            bg_r = r_rect.inflate(34, 18)
            pygame.draw.rect(screen, (255, 250, 210), bg_r, border_radius=18)
            pygame.draw.rect(screen, (255, 180, 50), bg_r, 3, border_radius=18)
            screen.blit(r_surf, r_rect)
    else:
        if stats.explosion_timer > 0:
            draw_explosion(screen, stats.explosion_pos)

        card = pygame.Rect(0, 0, 520, 250)
        card.center = (ai_settings.screen_width // 2, ai_settings.screen_height // 2 - 10)
        pygame.draw.rect(screen, (255, 255, 255), card, border_radius=26)
        pygame.draw.rect(screen, (255, 105, 165), card, 4, border_radius=26)

        title_font = pygame.font.SysFont("arial", 34, bold=True)
        sub_font = pygame.font.SysFont("arial", 22, bold=True)

        if stats.lost_message:
            lost_surf = title_font.render(stats.lost_message, True, (220, 20, 60))
            screen.blit(lost_surf, lost_surf.get_rect(center=(card.centerx, card.top + 48)))

            ans_surf = sub_font.render(stats.revealed_answer, True, (120, 20, 70))
            screen.blit(ans_surf, ans_surf.get_rect(center=(card.centerx, card.top + 96)))

            play_button.prep_msg("Yenidən Başla")
        else:
            welcome_surf = title_font.render("Pink Word Quest", True, (219, 68, 128))
            screen.blit(welcome_surf, welcome_surf.get_rect(center=(card.centerx, card.top + 52)))

            hint_surf = sub_font.render("Move with Left/Right arrows & catch the word!", True, (130, 30, 80))
            screen.blit(hint_surf, hint_surf.get_rect(center=(card.centerx, card.top + 98)))

            play_button.prep_msg("BAŞLA")

        play_button.rect.center = (card.centerx, card.bottom - 52)
        play_button.draw_button()

    sb.show_score()
    pygame.display.flip()
