# Change: Dynamic Snake Speed

## Change ID
CHG-0002

## Motivation
The current game has constant speed (10 FPS), which makes gameplay static. Progressive difficulty adds engagement and replayability.

## Problem Statement
Current implementation uses `self.clock.tick(10)` for constant framerate. The game doesn't become more challenging as the snake grows.

## Proposal
Implement dynamic speed that:
- Starts slow (e.g., 6-8 FPS)
- Gradually increases as the snake grows longer
- Caps at a maximum speed (e.g., 20-25 FPS) to remain playable

## Open Questions
1. What should be the initial speed?
2. At what rate should speed increase?
3. What should be the maximum speed cap?
4. Should the speed increase be linear or logarithmic?

## Impact
- File to modify: `src/snake/game.py`
- No new dependencies required
- No breaking changes to existing API