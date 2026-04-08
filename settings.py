
class Setting:
    '''A class to store all the settings for the game.'''
    def __init__(self):
        #Screen settings.
        self.screen_width = 1200
        self.screen_length = 800
        self.bg_color = (230,230,230)
        
        # Ship setting.
        self.ship_limit = 3

        # Bullets settings.
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullet_allowed = 3

        # Alien settings.
        self.fleet_drop_speed = 10
        self.scale_alien_score = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize the settings that change throughout the game."""
        self.ship_speed = 1.5
        self.alien_speed = 1.0
        self.bullet_speed = 2.0

        # Direction of the fleet: 1 represents right; -1 represents left.
        self.fleet_direction = 1

        # Alien score settings.
        self.alien_points = 50

    def increase_speed(self):
        """Increase the speed when the player levels up. 
        Also increase the points of the aliens."""
        self.ship_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_points = int(self.scale_alien_score * self.alien_points) 
