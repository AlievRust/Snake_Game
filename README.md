# Snake Game

A simple snake game implementation with dynamic difficulty.

## Features

- Classic snake gameplay with grid movement
- **Dynamic speed progression** - the game starts slow and gradually accelerates as you score
- High score leaderboard (top 10)
- WASD and arrow key controls

### Speed Mechanics

The game features dynamic speed that increases with your score:

| Score | Speed (FPS) |
|-------|------------|
| 0 | 6 |
| 10 | 6.5 |
| 50 | 8.5 |
| 100 | 11 |
| 200 | 16 |
| 380+ | 25 (max) |

- **Initial speed:** 6 FPS
- **Increment:** +0.5 FPS per food item (10 points)
- **Maximum speed:** 25 FPS
- Speed resets to 6 FPS on game restart

## Project Structure

- `AGENTS.md` - Agent documentation
- `openspec/` - Open specifications
  - `project.md` - Project specification
- `changes/` - Change logs
- `archive/` - Archived files
- `specs/` - Additional specifications
- `src/` - Source code
  - `snake/` - Snake game package
    - `__init__.py` - Package initialization
    - `game.py` - Game implementation
- `tests/` - Test files
  - `test_smoke.py` - Smoke tests
- `pyproject.toml` - Project configuration
- `README.md` - This file

## Installation

```bash
pip install -e .
```

## Running Tests

```bash
pytest
```