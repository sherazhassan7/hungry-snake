# Hungry Snake

The classic Snake game, written in Python with Pygame. I made it as my final project for Code in Place 2026, Stanford's free introductory programming course.

Steer the snake to the red food. Each piece you eat makes the snake one block longer and adds a point to your score. Run into a wall or your own tail, and the game is over.

## Controls

| Key | Action |
|---|---|
| Any key | Start the game |
| Arrow keys | Change direction |
| R | Restart after game over |

## Run it

```bash
pip install pygame
python3 snake.py
```

## Details

- A 50 × 30 grid of 20-pixel cells (a 1000 × 600 window)
- Runs at 10 frames per second
- Start screen, live score, and a game-over screen with your final score
- The whole game is one file, `snake.py`, at about 100 lines
