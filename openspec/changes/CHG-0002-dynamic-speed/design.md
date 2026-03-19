# Design: Dynamic Snake Speed

## Decisions

### 1. Initial Speed
**Decision:** 6 FPS

Justification: 
- Very slow for beginners
- Gives time to learn controls
- Noticeably slower than current 10 FPS

### 2. Speed Increase Rate
**Decision:** +0.5 FPS per food item eaten

Justification:
- Linear progression is predictable
- Each food = +10 points, so +0.5 FPS per 10 points feels balanced
- Snake can reach max speed after ~38 food items (challenging playtime)

### 3. Maximum Speed Cap
**Decision:** 25 FPS

Justification:
- ~4x faster than initial speed
- Challenging but still controllable
- Higher ceiling for skilled players

### 4. Progression Formula
**Decision:** Linear

```python
fps = min(initial_speed + (score / 10) * 0.5, max_speed)
```

Where:
- `initial_speed = 6`
- `max_speed = 25`
- Each food adds 10 to score, so `score / 10` = number of food eaten
- Multiplier `0.5` gives +0.5 FPS per food

## Implementation Details

### Changes to `Game` class

1. Add constants:
```python
INITIAL_SPEED = 6
MAX_SPEED = 25
SPEED_INCREMENT = 0.5
```

2. Add method `calculate_speed()`:
```python
def calculate_speed(self) -> int:
    """Calculate current FPS based on score."""
    fps = self.INITIAL_SPEED + (self.score / 10) * self.SPEED_INCREMENT
    return int(min(fps, self.MAX_SPEED))
```

3. Update `run()` method:
```python
self.clock.tick(self.calculate_speed())  # Instead of self.clock.tick(10)
```

4. Update `_restart_game()` method:
No changes needed - speed is calculated dynamically from `self.score` which is reset.

## Testing Considerations
- Verify speed starts at 6 FPS
- Verify speed increases by 0.5 FPS per food
- Verify speed caps at 25 FPS
- Verify speed resets to 6 FPS on game restart
- Game should remain playable at max speed