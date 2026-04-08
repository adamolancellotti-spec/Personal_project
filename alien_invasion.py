import sys
from time import sleep

from pathlib import Path
import json

import pygame

from settings import Setting
from gamestats import GameStats
from button import Button, Difficulty_button
from scoreboard import Scoreboard

from ship import Ship
from bullet import Bullet
from alien import Alien

class AlienInvasion:
    '''Main class for managing game assets and behavior.'''
    def __init__(self):
        '''Initialize the game and create its resources.'''
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Setting()

        self.screen = pygame.display.set_mode((self.settings.screen_width, 
                                              self.settings.screen_length)) 
        # For full screen decomment the following lines and comment the previous one:

        # self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN) 
        # self.settings.screen_width = self.screen.get_rect().width
        # self.settings.screen_length = self.screen.get_rect().height
        
        # Title of the game window.
        pygame.display.set_caption('Alien Invasion game.')

        # Create an instance to store game statistics and create a scoreboard.
        self.stats = GameStats(self)
        self.scoreboard = Scoreboard(self)
        # Create instances of ship, group of bullets and group of aliens.
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

        # Instances of play and difficulties buttons.
        self.play_button = Button(self, "Play")
        self.difficulty_buttons = [
            Difficulty_button(self, "Easy", "Easy", -300, 1.0), 
            Difficulty_button(self, "Medium", "Medium", 0, 1.1), 
            Difficulty_button(self, "Hard", "Hard", 300, 1.3)
        ]
       
        # Flags used for controlling the state of the game.
        self.game_active = False
        self.difficulty_chosen = False

    def run_game(self):
        '''Start the main game loop.'''
        while True:
            self._check_events() 

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen() 
            self.clock.tick(60)
    
    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._save_high_score()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_button(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                self._check_keydown(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup(event)

    def _check_button(self, mouse_pos):
        """It checks for buttons clicks and responds accordingly."""
        if not self.game_active:
            for diff_button in self.difficulty_buttons:
                if diff_button.rect.collidepoint(mouse_pos):
                   self.settings.difficulty = diff_button.difficulty
                   self.settings.speedup_scale = diff_button.difficulty_scaling
                   self.difficulty_chosen = True     
            if self.play_button.rect.collidepoint(mouse_pos) and self.difficulty_chosen:
                self._start_game()
            
        
    def _start_game(self):
        """Start a new game."""
        # Reset the game statistics to start a new game.
        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.scoreboard.prep_images()
        self.game_active = True

        # Delete existing bullets and aliens.
        self.bullets.empty()
        self.aliens.empty()

        # Create a new fleet of aliens and center the ship.
        self._create_fleet()
        self.ship.center_ship()

        # Not visible pointer when game is active.
        pygame.mouse.set_visible(False)

    def _check_keydown(self, event):
        '''Respond to key presses'''
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_p and not self.game_active and self.difficulty_chosen:
            self._start_game()
        elif event.key == pygame.K_q:
                self._save_high_score()
                sys.exit()

    def _save_high_score(self):
        """Store the high score in a file."""
        path = Path("Record.json")
        contents = json.dumps(self.stats.high_score)
        path.write_text(contents)

    def _check_keyup(self, event):
        '''Respond to keyrelease'''
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False    

    def _create_fleet(self):
        """Fleet of aliens."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_length - 3 * alien_height):
            while current_x < (self.settings.screen_width -  2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += (2 * alien_width)
            # New row of aliens
            current_x = alien_width
            current_y += 2 * alien_height

        
    def _create_alien(self, x_position, y_position):
        """Create an alien, it assign it a position and add it to the fleet."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)
    
    def _check_fleet_edges(self):
        """It checks if any alien has reached the edge of the screen, and if so,
        it changes the direction of the fleet and drops it down."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break
    
    def _change_fleet_direction(self):
        """It changes the direction of the fleet and drops it down."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1
    
    def _update_screen(self):
        '''Update images on the screen and flip to the new screen.'''
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.scoreboard.show_score()

        # If the game is inactive, draw the difficulty buttons.
        # Once the difficulty is chosen, draw the play button and delete the difficulty buttons.
        if not self.game_active:
            if not self.difficulty_chosen:
                for diff_button in self.difficulty_buttons:
                    diff_button.draw_button()
            else: 
                self.play_button.draw_button()
                pygame.display.flip()
        pygame.display.flip()
    
    def _fire_bullet(self):
        '''Create a new bullet and add it to the group of bullets'''
        if len(self.bullets) < self.settings.bullet_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        '''Update the position of the bullets and remove the old ones.'''
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0 :
                self.bullets.remove(bullet)

        self._check_aliens_bullets_collision()

    def _check_aliens_bullets_collision(self):
        """Check for any bullets that have hit aliens.
          If so, get rid of the bullet and the alien."""
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        ) 
        if collisions:
            # Update the score for each alien hit. The value of each alien is stored in settings.
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.scoreboard.prep_score()
            self.scoreboard.check_high_score()
        # If the entire fleet is destroyed, start a new level.
        if not self.aliens:
           self._start_new_level()

    def _start_new_level(self):
        """Start a new level whenever all the aliens have been defeated. 
        Update the level, speed up the game, and create a new fleet."""
        self.bullets.empty()
        self._create_fleet()
        self.settings.increase_speed()       
        self.stats.level += 1
        self.scoreboard.prep_level()

    def _update_aliens(self):
        '''Update the position of all aliens in the fleet.'''
        self._check_fleet_edges()
        self.aliens.update()
        # Check for collisions between the ship and aliens.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        
        # Check for aliens that reach the bottom of the screen.
        self._check_aliens_bottom()

    def _ship_hit(self):
        """Respond to the ship being hit by an alien."""
        if self.stats.ship_left > 0:
            self.stats.ship_left -= 1
            self.scoreboard.prep_ships()
            self.bullets.empty()
            self.aliens.empty()

            self._create_fleet()
            self.ship.center_ship()

            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_length:
                self._ship_hit()
                break

# Run the game.
if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()