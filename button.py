import pygame.font


class Button:
    """Oyunu başlatmaq üçün şirin çəhrayı Başla düyməsi."""

    def __init__(self, ai_settings, screen, msg):
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.width, self.height = 250, 64
        self.button_color = (255, 75, 145)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont("arial", 28, bold=True)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = (self.screen_rect.centerx, self.screen_rect.centery + 45)
        self.prep_msg(msg)

    def prep_msg(self, msg):
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect(center=self.rect.center)

    def draw_button(self):
        pygame.draw.rect(self.screen, (205, 45, 110), self.rect.move(0, 5), border_radius=28)
        pygame.draw.rect(self.screen, self.button_color, self.rect, border_radius=28)
        self.screen.blit(self.msg_image, self.msg_image_rect)
