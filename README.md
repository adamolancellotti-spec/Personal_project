# Alien Invasion Game

A classic space shooter game built with Pygame. Defend your ship against waves of descending aliens by shooting down invaders.

## Features

- **Interactive Gameplay**: Control a ship with keyboard controls to shoot down aliens
- **Progressive Difficulty**: Game difficulty increases as you clear each level
- **Scoring System**: Earn points for each alien destroyed, with point values increasing per level
- **High Score Tracking**: Persistent high score storage using JSON
- **Difficulty Modes**: Choose between different difficulty levels at the start
- **Live Stats**: Real-time display of current score, high score, and remaining ships
- **Visuals**: Game window with sprite-based graphics
- **Multiple Lives**: Start with 3 ships; game ends when all are lost

## Requirements

- Python 3.x
- Pygame

## Installation

1. **Clone or download the project** to your local machine

2. **Install Pygame** if not already installed:
   ```bash
   pip install pygame
   ```

## How to Run

Navigate to the project directory and run:

```bash
python alien_invasion.py
```

## Game Controls

- **Left Arrow** / **A Key**: Move ship left
- **Right Arrow** / **D Key**: Move ship right
- **Space Bar**: Fire bullets
- **Q Key**: Quit game
- **Play Button**: Start or restart the game at the initial menu

## Game Mechanics

- **Ship**: Control your ship to avoid alien fire and position yourself to shoot aliens
- **Bullets**: Limited to 3 bullets on screen at once; fire as quickly as needed
- **Fleet Behavior**: Aliens move horizontally and drop down when hitting screen edges
- **Level Progression**: Clear all aliens to advance to the next level
- **Speed Increases**: Ship speed, alien speed, and bullet speed all increase per level

## Project Structure

```
AlienInvasion/
├── alien_invasion.py      # Main game class and event loop
├── settings.py            # Game configuration and settings
├── gamestats.py           # Game state and statistics tracking
├── scoreboard.py          # Score display and management
├── ship.py                # Player ship class
├── alien.py               # Alien enemy class
├── bullet.py              # Bullet projectile class
├── button.py              # UI buttons (Play, Difficulty selection)
├── Record.json            # Persistent high score storage
├── images/                # Game assets
│   ├── ship.bmp           # Ship sprite
│   └── alien.bmp          # Alien sprite
└── README.md              # This file
```

## File Descriptions

| File | Purpose |
|------|---------|
| `alien_invasion.py` | Core game engine; manages game loop, events, and object interactions |
| `settings.py` | Centralized game configuration (screen size, speeds, points, limits) |
| `gamestats.py` | Tracks game state (level, score, lives) |
| `scoreboard.py` | Handles score rendering and display on screen |
| `ship.py` | Player ship logic (movement, drawing) |
| `alien.py` | Enemy alien logic (movement, drawing) |
| `bullet.py` | Projectile logic (movement, drawing, collision) |
| `button.py` | Button UI components for menu interactions |

## Notes

- Game starting by playing the `alien_invasion.py` script.
- Game settings can be adjusted in `settings.py` (screen size, speeds, difficulty)
- High scores are saved to `Record.json` for persistence across game sessions
- To play in fullscreen, uncomment the fullscreen initialization code in `alien_invasion.py` (lines 30-33)

## Game Difficulty Modes

Select a difficulty at the start menu to adjust:
- Enemy speeds
- Bullet speeds
- Ship speeds
- Point values

## Tips for Playing

- Survive as long as possible by dodging aliens
- Clear entire alien fleets to advance levels
- Aim for high scores by destroying aliens efficiently
- Points increase with each level, making later levels more rewarding

## License

This project is a personal learning project based on game development concepts.
