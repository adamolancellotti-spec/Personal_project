import pygame.font

class Button:
    """Creation of buttons."""

    def __init__(self, ai_game, msg):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Button dimensions and properties.
        self.width, self.height = 200, 50
        self.button_color = (0, 0, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Render the message as an image and center it on the button."""
        self.msg_image = self.font.render(msg, True, self.text_color, 
                                          self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Draw the button on the screen, when needed."""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

class Difficulty_button(Button):
    """A inheriting class of Button for the difficulty buttons."""

    def __init__(self, ai_game, msg, difficulty, spacing, difficulty_scaling):
        super().__init__(ai_game, msg)
        self.width, self.height = 200, 50
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.centery = self.screen_rect.centery + 60
        self.rect.centerx = self.screen_rect.centerx + spacing

        self.difficulty = difficulty
        self.difficulty_scaling = difficulty_scaling
        self._prep_msg(msg)