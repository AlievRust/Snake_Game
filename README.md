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

Requires Python 3.10 or newer.

### First run on Windows PowerShell

From the project directory:

```powershell
cd C:\Users\xrust\YandexDisk\Neuro\Pet_projects\Snake
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m snake.main
```

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Then close and reopen PowerShell, activate the environment again, and start the game:

```powershell
.\.venv\Scripts\Activate.ps1
python -m snake.main
```

### If `.venv` already exists

```powershell
cd C:\Users\xrust\YandexDisk\Neuro\Pet_projects\Snake
.\.venv\Scripts\Activate.ps1
python -m snake.main
```

You can also start the game without activating the environment:

```powershell
.\.venv\Scripts\python.exe -m snake.main
```

## Controls

- Move: arrow keys or WASD
- Restart after game over: SPACE
- Exit: ESC or close the game window

## Updating Dependencies

Run this after changing dependencies in `pyproject.toml`:

```powershell
python -m pip install -e .
```

## Running Tests

```powershell
pytest
```
