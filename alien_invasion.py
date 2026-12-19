import pygame
from pygame.sprite import Group
from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
import game_functions as gf


def run_game():
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Pink Word Quest - Alien Invasion")

    play_button = Button(ai_settings, screen, "START")
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)
    ship = Ship(ai_settings, screen)
    aliens = Group()

    clock = pygame.time.Clock()

    while True:
        dt = clock.tick(60) / 1000.0
        gf.check_events(ai_settings, screen, stats, play_button, ship, aliens)
        gf.update_game(ai_settings, screen, stats, ship, aliens, dt)
        gf.update_screen(ai_settings, screen, stats, sb, ship, aliens, play_button)


if __name__ == "__main__":
    run_game()
