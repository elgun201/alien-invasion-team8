import sys
import random
import math
import pygame
from alien import Alien

# Hər səviyyə üçün ən azı 12 mümkün sualdan ibarət lüğət (Dictionary)
QUESTION_BANK = {
    "A2": [
        {
            "cefr": "A2",
            "prompt": "Definition (A2): Someone who travels on a bus, train, or plane.",
            "correct": "Passenger",
            "options": ["Passenger", "Mechanic", "Neighbor"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): Something you buy to remember a holiday.",
            "correct": "Souvenir",
            "options": ["Souvenir", "Receipt", "Luggage"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): Bags and suitcases you take when traveling.",
            "correct": "Luggage",
            "options": ["Luggage", "Furniture", "Curtain"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): A person whose job is to repair cars.",
            "correct": "Mechanic",
            "options": ["Mechanic", "Journalist", "Architect"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): A piece of paper showing what you paid in a shop.",
            "correct": "Receipt",
            "options": ["Receipt", "Magazine", "Passport"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): A book with maps or information for tourists.",
            "correct": "Guidebook",
            "options": ["Guidebook", "Notebook", "Dictionary"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): The season between summer and winter.",
            "correct": "Autumn",
            "options": ["Autumn", "Spring", "Midday"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): Someone who lives very close to your house.",
            "correct": "Neighbor",
            "options": ["Neighbor", "Stranger", "Customer"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): A building where you can borrow books to read.",
            "correct": "Library",
            "options": ["Library", "Bakery", "Pharmacy"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): Feeling very tired and needing to rest.",
            "correct": "Exhausted",
            "options": ["Exhausted", "Excited", "Polite"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): Food cooked outside over a fire in summer.",
            "correct": "Barbecue",
            "options": ["Barbecue", "Breakfast", "Dessert"],
        },
        {
            "cefr": "A2",
            "prompt": "Definition (A2): An official document needed to travel abroad.",
            "correct": "Passport",
            "options": ["Passport", "Postcard", "Ticket"],
        },
    ],
    "B1": [
        {
            "cefr": "B1",
            "prompt": "Definition (B1): Feeling worried or nervous about something.",
            "correct": "Anxious",
            "options": ["Anxious", "Generous", "Ordinary"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): To succeed in doing something difficult.",
            "correct": "Achieve",
            "options": ["Achieve", "Postpone", "Pretend"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): To delay an event until a later time.",
            "correct": "Postpone",
            "options": ["Postpone", "Prevent", "Predict"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): Willing to give money or help freely.",
            "correct": "Generous",
            "options": ["Generous", "Stubborn", "Curious"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): Able to be trusted to do what is expected.",
            "correct": "Reliable",
            "options": ["Reliable", "Fragile", "Temporary"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): To make something less or smaller in amount.",
            "correct": "Reduce",
            "options": ["Reduce", "Expand", "Maintain"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): Happening or lasting only for a short time.",
            "correct": "Temporary",
            "options": ["Temporary", "Permanent", "Ancient"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): To say what you think will happen in the future.",
            "correct": "Predict",
            "options": ["Predict", "Complain", "Refuse"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): Something that blocks your way or makes progress hard.",
            "correct": "Obstacle",
            "options": ["Obstacle", "Advantage", "Solution"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): Wanting to know or learn about something.",
            "correct": "Curious",
            "options": ["Curious", "Careless", "Jealous"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): To convince someone to agree with or do something.",
            "correct": "Persuade",
            "options": ["Persuade", "Ignore", "Apologize"],
        },
        {
            "cefr": "B1",
            "prompt": "Definition (B1): Easily broken or damaged.",
            "correct": "Fragile",
            "options": ["Fragile", "Flexible", "Durable"],
        },
    ],
    "C1": [
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Present, appearing, or found everywhere.",
            "correct": "Ubiquitous",
            "options": ["Ubiquitous", "Ephemeral", "Ambiguous"],
        },
        {
            "cefr": "C1",
            "prompt": "Usage (C1): His _______ remarks offended everyone at the meeting.",
            "correct": "disparaging",
            "options": ["disparaging", "benevolent", "meticulous"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Lasting for a very short period of time.",
            "correct": "Ephemeral",
            "options": ["Ephemeral", "Perpetual", "Resilient"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Showing great attention to detail; very careful.",
            "correct": "Meticulous",
            "options": ["Meticulous", "Impulsive", "Superficial"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Open to more than one interpretation; unclear.",
            "correct": "Ambiguous",
            "options": ["Ambiguous", "Explicit", "Coherent"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Able to recover quickly from difficult conditions.",
            "correct": "Resilient",
            "options": ["Resilient", "Vulnerable", "Apathetic"],
        },
        {
            "cefr": "C1",
            "prompt": "Usage (C1): She gave a _______ summary that covered every point briefly.",
            "correct": "succinct",
            "options": ["succinct", "verbose", "erratic"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Making a problem or bad situation worse.",
            "correct": "Exacerbate",
            "options": ["Exacerbate", "Alleviate", "Substantiate"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Practical and focused on realistic results.",
            "correct": "Pragmatic",
            "options": ["Pragmatic", "Idealistic", "Dogmatic"],
        },
        {
            "cefr": "C1",
            "prompt": "Usage (C1): The evidence was too _______ to prove him guilty.",
            "correct": "tenuous",
            "options": ["tenuous", "irrefutable", "profound"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): Completely lacking interest, enthusiasm, or concern.",
            "correct": "Apathetic",
            "options": ["Apathetic", "Zealous", "Inquisitive"],
        },
        {
            "cefr": "C1",
            "prompt": "Definition (C1): To make an unpleasant feeling or problem less severe.",
            "correct": "Alleviate",
            "options": ["Alleviate", "Aggravate", "Instigate"],
        },
    ],
    "FILL_BLANKS": [
        {
            "cefr": "B1",
            "prompt": "Fill in the blank: She has been working here _______ 2019.",
            "correct": "since",
            "options": ["since", "for", "during"],
        },
        {
            "cefr": "B1",
            "prompt": "Fill in the blank: If I _______ more time, I would learn Japanese.",
            "correct": "had",
            "options": ["had", "have", "will have"],
        },
        {
            "cefr": "B2",
            "prompt": "Fill in the blank: Despite _______ tired, they continued hiking.",
            "correct": "feeling",
            "options": ["feeling", "to feel", "felt"],
        },
        {
            "cefr": "B1",
            "prompt": "Fill in the blank: By the time we arrived, the movie _______.",
            "correct": "had started",
            "options": ["had started", "has started", "starts"],
        },
        {
            "cefr": "B1",
            "prompt": "Fill in the blank: You _______ wear a seatbelt; it is the law.",
            "correct": "must",
            "options": ["must", "might", "could"],
        },
        {
            "cefr": "B2",
            "prompt": "Fill in the blank: I look forward to _______ from you soon.",
            "correct": "hearing",
            "options": ["hearing", "hear", "heard"],
        },
        {
            "cefr": "B1",
            "prompt": "Fill in the blank: Neither Tom _______ his brother likes coffee.",
            "correct": "nor",
            "options": ["nor", "or", "and"],
        },
        {
            "cefr": "B2",
            "prompt": "Fill in the blank: She succeeded _______ passing the final exam.",
            "correct": "in",
            "options": ["in", "on", "at"],
        },
        {
            "cefr": "B1",
            "prompt": "Fill in the blank: This is the house _______ I grew up.",
            "correct": "where",
            "options": ["where", "which", "who"],
        },
        {
            "cefr": "B2",
            "prompt": "Fill in the blank: Had I known about the traffic, I _______ earlier.",
            "correct": "would have left",
            "options": ["would have left", "will leave", "left"],
        },
        {
            "cefr": "B1",
            "prompt": "Fill in the blank: He apologized _______ being late to the class.",
            "correct": "for",
            "options": ["for", "about", "of"],
        },
        {
            "cefr": "B2",
            "prompt": "Fill in the blank: Not only _______ smart, but she is also kind.",
            "correct": "is she",
            "options": ["is she", "she is", "she was"],
        },
    ],
}

ALL_LEVELS = [
    {"name": "Level 1: A2 Definitions", "time": 15.0, "bank_key": "A2", "count": 2, "reward": "Pink Star Medal (+100 Bonus)"},
    {"name": "Level 2: B1 Definitions", "time": 14.0, "bank_key": "B1", "count": 2, "reward": "Sweet Crown Badge (+200 Bonus)"},
    {"name": "Level 3: C1 Questions", "time": 13.0, "bank_key": "C1", "count": 2, "reward": "Diamond Trophy (+300 Bonus)"},
    {"name": "Level 4: Fill in the Blanks", "time": 12.0, "bank_key": "FILL_BLANKS", "count": 3, "reward": "Grand Master Tiara (+400 Bonus)"},
]

BG_ELEMENTS = [
    {"type": "cloud", "x": 130.0, "y": 140.0, "r": 28, "speed_x": 0.45, "speed_y": 0.65},
    {"type": "cloud", "x": 520.0, "y": 260.0, "r": 34, "speed_x": -0.35, "speed_y": 0.60},
    {"type": "cloud", "x": 850.0, "y": 410.0, "r": 26, "speed_x": 0.50, "speed_y": 0.70},
    {"type": "cloud", "x": 250.0, "y": 510.0, "r": 30, "speed_x": -0.30, "speed_y": 0.62},
    {"type": "heart", "x": 190.0, "y": 310.0, "r": 8, "speed_x": 0.40, "speed_y": 0.90},
    {"type": "heart", "x": 740.0, "y": 190.0, "r": 9, "speed_x": -0.45, "speed_y": 0.85},
    {"type": "heart", "x": 630.0, "y": 520.0, "r": 7, "speed_x": 0.35, "speed_y": 0.95},
    {"type": "star", "x": 380.0, "y": 180.0, "r": 5, "speed_x": 0.25, "speed_y": 0.80},
    {"type": "star", "x": 910.0, "y": 290.0, "r": 6, "speed_x": -0.25, "speed_y": 0.82},
    {"type": "star", "x": 95.0, "y": 450.0, "r": 5, "speed_x": 0.30, "speed_y": 0.88},
]


def update_background(ai_settings, game_active):
    scroll_boost = 1.7 if game_active else 0.45
    for item in BG_ELEMENTS:
        item["x"] += item["speed_x"]
        item["y"] += item["speed_y"] * scroll_boost

        if item["x"] > ai_settings.screen_width + 50:
            item["x"] = -50
        elif item["x"] < -50:
            item["x"] = ai_settings.screen_width + 50

        if item["y"] > ai_settings.screen_height - 50:
            item["y"] = 75


def spawn_options(ai_settings, screen, options, correct_answer, aliens):
    """Yuxarıda 3 variantı təsadüfi ardıcıllıqla yan-yana yerləşdirir."""
    aliens.empty()
    shuffled = list(options)
    random.shuffle(shuffled)

    spacing = ai_settings.screen_width // 4
    for idx, word in enumerate(shuffled):
        alien = Alien(ai_settings, screen, word=word, is_correct=(word == correct_answer))
        alien.x = float(spacing * (idx + 1) - alien.rect.width // 2)
        alien.rect.x = int(alien.x)
        alien.rect.y = 95
        aliens.add(alien)


def prepare_level_tasks(stats):
    """Cari səviyyə üçün lüğətdən təsadüfi suallar seçir."""
    level_cfg = ALL_LEVELS[stats.level - 1]
    pool = QUESTION_BANK[level_cfg["bank_key"]]
    stats.active_level_tasks = random.sample(pool, level_cfg["count"])
    stats.total_tasks = len(stats.active_level_tasks)


def load_round(ai_settings, screen, stats, ship, aliens):
    """Cari level və tapşırığa uyğun sualı və 3 variantı yükləyir."""
    ship.center_ship()

    level_cfg = ALL_LEVELS[stats.level - 1]
    if not stats.active_level_tasks or stats.task_index == 0:
        prepare_level_tasks(stats)

    task_data = stats.active_level_tasks[stats.task_index]

    stats.stage_name = level_cfg["name"]
    stats.time_left = level_cfg["time"]
    stats.cefr_level = task_data["cefr"]
    stats.current_prompt = task_data["prompt"]
    stats.correct_answer = task_data["correct"]
    stats.current_options = task_data["options"]

    spawn_options(ai_settings, screen, stats.current_options, stats.correct_answer, aliens)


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
    """Level tamamlandıqda mükafat və bonus xal hesablayır."""
    reward_name = ALL_LEVELS[stats.level - 1]["reward"]
    stats.rewards_earned.append(reward_name)
    stats.reward_title = f"LEVEL {stats.level} REWARD: {reward_name}"
    stats.reward_timer = 150
    stats.score += stats.level * 100
    return reward_name


def spawn_win_hearts(ai_settings, stats):
    """Oyunçu qalib gəldikdə ekranda çiçək kimi açan sevgi ürəkləri yaradır."""
    heart_colors = [
        (255, 20, 110),
        (255, 75, 145),
        (255, 115, 175),
        (235, 35, 95),
        (255, 150, 195),
    ]
    hearts = []
    for _ in range(42):
        hearts.append({
            "x": random.uniform(40, ai_settings.screen_width - 40),
            "y": random.uniform(90, ai_settings.screen_height - 40),
            "vx": random.uniform(-1.4, 1.4),
            "vy": random.uniform(-2.6, -0.8),
            "size": random.uniform(4.0, 12.0),
            "target_size": random.uniform(16.0, 32.0),
            "grow_speed": random.uniform(0.35, 0.75),
            "pulse_phase": random.uniform(0, math.pi * 2),
            "color": random.choice(heart_colors),
        })
    stats.win_hearts = hearts


def update_win_hearts(ai_settings, stats):
    """Qalibiyyət ürəklərini böyüdür və yuxarıya doğru üzdürür."""
    for h in stats.win_hearts:
        if h["size"] < h["target_size"]:
            h["size"] += h["grow_speed"]
        h["pulse_phase"] += 0.12
        h["x"] += h["vx"] + math.sin(h["pulse_phase"]) * 0.5
        h["y"] += h["vy"]

        if h["y"] < 65:
            h["y"] = ai_settings.screen_height - 20
            h["x"] = random.uniform(40, ai_settings.screen_width - 40)
            h["size"] = 5.0


def handle_wrong_choice(ai_settings, screen, stats, ship, aliens):
    """Səhv sözdə 1 can çıxır, sözlər yox olur və yuxarıda yenidən 3-lü gəlir."""
    stats.ships_left -= 1
    aliens.empty()

    if stats.ships_left > 0:
        ship.center_ship()
        spawn_options(ai_settings, screen, stats.current_options, stats.correct_answer, aliens)
    else:
        stats.explosion_pos = ship.rect.center
        stats.explosion_timer = 160
        stats.broken_heart_timer = 180
        stats.end_title = "YOU LOST!"
        stats.revealed_answer = f"Correct answer: {stats.correct_answer}"
        stats.game_active = False


def update_game(ai_settings, screen, stats, ship, aliens, dt):
    update_background(ai_settings, stats.game_active)

    if stats.reward_timer > 0:
        stats.reward_timer -= 1

    if not stats.game_active:
        if stats.explosion_timer > 0:
            stats.explosion_timer -= 1
        if stats.broken_heart_timer > 0:
            stats.broken_heart_timer -= 1
        if stats.win_hearts:
            update_win_hearts(ai_settings, stats)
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
            stats.task_index += 1

            if stats.task_index >= stats.total_tasks:
                grant_level_reward(stats)
                if stats.level < len(ALL_LEVELS):
                    stats.level += 1
                    stats.task_index = 0
                    stats.active_level_tasks = []
                    ai_settings.increase_speed()
                    load_round(ai_settings, screen, stats, ship, aliens)
                else:
                    aliens.empty()
                    stats.end_title = f"YOU WON! ALL {len(ALL_LEVELS)} LEVELS COMPLETED!"
                    stats.revealed_answer = f"Final Score: {stats.score} | Rewards: {len(stats.rewards_earned)}"
                    spawn_win_hearts(ai_settings, stats)
                    stats.game_active = False
            else:
                load_round(ai_settings, screen, stats, ship, aliens)
        else:
            handle_wrong_choice(ai_settings, screen, stats, ship, aliens)


def draw_cute_background(screen, ai_settings):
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


def draw_bottom_prompt_bar(screen, ai_settings, prompt_text):
    """Sual / Definition / Cümlə tamamlama mətnini ekranın ALTINDA sabit paneldə göstərir."""
    bar_rect = pygame.Rect(0, ai_settings.screen_height - 74, ai_settings.screen_width, 74)
    pygame.draw.rect(screen, (255, 255, 255), bar_rect)
    pygame.draw.line(
        screen, (255, 105, 165),
        (0, ai_settings.screen_height - 74),
        (ai_settings.screen_width, ai_settings.screen_height - 74), 4
    )

    font = pygame.font.SysFont("arial", 21, bold=True)
    text_surf = font.render(prompt_text, True, (110, 20, 60))
    screen.blit(text_surf, text_surf.get_rect(center=bar_rect.center))


def draw_explosion(screen, pos):
    cx, cy = pos
    colors = [(255, 20, 147), (255, 105, 180), (255, 182, 193), (255, 215, 0)]
    for i in range(18):
        angle = (2 * math.pi / 18) * i
        dist = 38 + (i % 3) * 20
        px = int(cx + math.cos(angle) * dist)
        py = int(cy + math.sin(angle) * dist)
        pygame.draw.circle(screen, colors[i % len(colors)], (px, py), 15 - (i % 4) * 2)


def draw_heart_shape(screen, cx, cy, size, color):
    """Verilən ölçüdə hamar ürək forması çəkir."""
    points = []
    for deg in range(0, 360, 10):
        t = math.radians(deg)
        hx = 16 * (math.sin(t) ** 3)
        hy = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        points.append((int(cx + hx * (size / 16.0)), int(cy + hy * (size / 16.0))))
    if len(points) >= 3:
        pygame.draw.polygon(screen, color, points)


def draw_big_broken_heart(screen, ai_settings, timer):
    """Oyunçu uduzduqda ekranın ortasında iki yerə bölünən böyük qırıq ürək çəkir."""
    cx = ai_settings.screen_width // 2
    cy = 155
    size = 86

    # Zaman keçdikcə sol və sağ yarılar bir-birindən ayrılır və aşağı əyilir
    progress = min(1.0, (180 - timer) / 55.0)
    split_gap = int(6 + progress * 24)
    drop_y = int(progress * 14)

    heart_color = (225, 25, 75)
    outline_color = (150, 10, 45)

    # Ürəyin sol və sağ yarılarının nöqtələri + ortada ziqzaq sınıq xətti
    left_pts = []
    for deg in range(180, 361, 8):
        t = math.radians(deg)
        hx = 16 * (math.sin(t) ** 3)
        hy = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        left_pts.append((int(cx - split_gap + hx * (size / 16.0)), int(cy + drop_y + hy * (size / 16.0))))

    # Ziqzaq sınıq kənar (aşağıdan yuxarıya)
    crack_offsets = [
        (0, int(size * 0.85)),
        (-10, int(size * 0.45)),
        (8, int(size * 0.12)),
        (-9, int(-size * 0.22)),
        (6, int(-size * 0.52)),
        (0, int(-size * 0.72)),
    ]
    for ox, oy in crack_offsets:
        left_pts.append((cx - split_gap + ox, cy + drop_y + oy))

    right_pts = []
    for deg in range(0, 181, 8):
        t = math.radians(deg)
        hx = 16 * (math.sin(t) ** 3)
        hy = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        right_pts.append((int(cx + split_gap + hx * (size / 16.0)), int(cy + drop_y + hy * (size / 16.0))))

    for ox, oy in reversed(crack_offsets):
        right_pts.append((cx + split_gap + ox, cy + drop_y + oy))

    pygame.draw.polygon(screen, heart_color, left_pts)
    pygame.draw.polygon(screen, outline_color, left_pts, 3)

    pygame.draw.polygon(screen, heart_color, right_pts)
    pygame.draw.polygon(screen, outline_color, right_pts, 3)


def draw_blooming_love_hearts(screen, win_hearts):
    """Qalibiyyət zamanı ekranda çiçək kimi açan sevgi ürəklərini çəkir."""
    for h in win_hearts:
        pulse = 1.0 + 0.12 * math.sin(h["pulse_phase"])
        draw_heart_shape(screen, h["x"], h["y"], h["size"] * pulse, h["color"])
        # Kiçik parıltı nöqtəsi
        pygame.draw.circle(
            screen,
            (255, 235, 245),
            (int(h["x"] - h["size"] * 0.32), int(h["y"] - h["size"] * 0.25)),
            max(2, int(h["size"] * 0.14)),
        )


def update_screen(ai_settings, screen, stats, sb, ship, aliens, play_button):
    draw_cute_background(screen, ai_settings)

    for alien in aliens.sprites():
        alien.draw_alien()

    if stats.game_active:
        ship.blitme()
        draw_bottom_prompt_bar(screen, ai_settings, stats.current_prompt)

        if stats.reward_timer > 0 and stats.reward_title:
            r_font = pygame.font.SysFont("arial", 21, bold=True)
            r_surf = r_font.render(stats.reward_title, True, (180, 20, 90))
            r_rect = r_surf.get_rect(center=(ai_settings.screen_width // 2, 195))
            bg_r = r_rect.inflate(34, 18)
            pygame.draw.rect(screen, (255, 250, 210), bg_r, border_radius=18)
            pygame.draw.rect(screen, (255, 180, 50), bg_r, 3, border_radius=18)
            screen.blit(r_surf, r_rect)
    else:
        if stats.explosion_timer > 0:
            draw_explosion(screen, stats.explosion_pos)

        # Qalibiyyət zamanı sevgi ürəkləri çiçək kimi açır
        if stats.win_hearts:
            draw_blooming_love_hearts(screen, stats.win_hearts)

        card_y_offset = 65 if (stats.end_title and "LOST" in stats.end_title) else -10
        card = pygame.Rect(0, 0, 580, 255)
        card.center = (ai_settings.screen_width // 2, ai_settings.screen_height // 2 + card_y_offset)
        pygame.draw.rect(screen, (255, 255, 255), card, border_radius=26)
        pygame.draw.rect(screen, (255, 105, 165), card, 4, border_radius=26)

        title_font = pygame.font.SysFont("arial", 28, bold=True)
        sub_font = pygame.font.SysFont("arial", 21, bold=True)

        if stats.end_title:
            color = (220, 20, 60) if "LOST" in stats.end_title else (219, 68, 128)
            end_surf = title_font.render(stats.end_title, True, color)
            screen.blit(end_surf, end_surf.get_rect(center=(card.centerx, card.top + 50)))

            ans_surf = sub_font.render(stats.revealed_answer, True, (120, 20, 70))
            screen.blit(ans_surf, ans_surf.get_rect(center=(card.centerx, card.top + 98)))

            play_button.prep_msg("Restart")

            # Uduzduqda böyük ürək ekranın yuxarı mərkəzində iki yerə bölünür
            if "LOST" in stats.end_title:
                draw_big_broken_heart(screen, ai_settings, stats.broken_heart_timer)
        else:
            welcome_surf = title_font.render("Pink Word Quest", True, (219, 68, 128))
            screen.blit(welcome_surf, welcome_surf.get_rect(center=(card.centerx, card.top + 50)))

            hint_surf = sub_font.render("Lvl 1: A2 | Lvl 2: B1 | Lvl 3: C1 | Lvl 4: Fill Blanks", True, (130, 30, 80))
            screen.blit(hint_surf, hint_surf.get_rect(center=(card.centerx, card.top + 98)))

            play_button.prep_msg("START")

        play_button.rect.center = (card.centerx, card.bottom - 52)
        play_button.draw_button()

    sb.show_score()
    pygame.display.flip()
