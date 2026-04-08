from pathlib import Path
import json

class GameStats:
    """Stats of alien invasion."""

    def __init__(self, ai_game):
        self.settings = ai_game.settings
        
        self.reset_stats()
        
        # Read the high score from the file, if it exists.
        path = Path("Record.json")
        if path.exists():
            contents = path.read_text()
            self.high_score = json.loads(contents)
        else:
            self.high_score = 0
        


    def reset_stats(self):
        """Initialize all statistics that can change during the game."""
        self.ship_left = self.settings.ship_limit

        # Initialize the score to 0 on each reset.
        self.score = 0

        # User's level.
        self.level = 1
