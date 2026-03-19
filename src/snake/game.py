"""Snake game module."""

import sys

try:
    import pygame
except ImportError:
    print("Error: pygame is not installed.")
    print("Install it with: pip install pygame")
    sys.exit(1)

from .snake import Snake
from .food import Food
from .leaderboard import Leaderboard


class Game:
    """Main game class handling the game loop."""

    INITIAL_SPEED = 6
    MAX_SPEED = 25
    SPEED_INCREMENT = 0.5

    def __init__(self):
        """Initialize the game."""
        pygame.init()
        self.screen = pygame.display.set_mode((640, 480))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.score = 0
        self.cell_size = 20
        self.snake = Snake()
        self.food = Food()
        self.leaderboard = Leaderboard()
        self.player_name = ""
        self.entering_name = False

    def run(self):
        """Run the main game loop."""
        while self.running:
            self._handle_events()
            if not self.game_over and not self.entering_name:
                self._update()
            self._render()
            self.clock.tick(self.calculate_speed())  # Dynamic speed based on score

        pygame.quit()
        sys.exit()

    def _handle_events(self):
        """Handle user input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif self.entering_name:
                    self._handle_name_input(event)
                elif self.game_over:
                    if event.key == pygame.K_SPACE:
                        # Check if score qualifies for leaderboard
                        if self.leaderboard.is_high_score(self.score):
                            self.entering_name = True
                            self.player_name = ""
                        else:
                            self._restart_game()
                else:
                    # Movement controls: arrows + WASD
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.turn("up")
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.turn("down")
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.turn("left")
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.turn("right")

    def calculate_speed(self) -> int:
        """Calculate current FPS based on score."""
        fps = self.INITIAL_SPEED + (self.score / 10) * self.SPEED_INCREMENT
        return int(min(fps, self.MAX_SPEED))

    def _handle_name_input(self, event):
        """Handle player name input for high score."""
        if event.key == pygame.K_RETURN:
            if self.player_name:
                self.leaderboard.add_score(self.player_name, self.score)
                self._restart_game()
        elif event.key == pygame.K_BACKSPACE:
            self.player_name = self.player_name[:-1]
        elif len(self.player_name) < 10 and event.unicode.isprintable():
            self.player_name += event.unicode

    def _update(self):
        """Update game state."""
        self.snake.move()
        
        # Check wall collision
        head = self.snake.get_head_position()
        grid_width = 640 // self.cell_size
        grid_height = 480 // self.cell_size
        
        if head[0] < 0 or head[0] >= grid_width or head[1] < 0 or head[1] >= grid_height:
            self.game_over = True
            return
        
        # Check self collision
        if self.snake.check_self_collision():
            self.game_over = True
            return
        
        # Check food collision
        if head == self.food.position:
            self.snake.grow()
            self.score += 10
            self.food.respawn(self.snake.get_body())

    def _render(self):
        """Render the game state to the screen."""
        self.screen.fill((0, 0, 0))
        
        # Draw snake
        for cell in self.snake.get_body():
            rect = pygame.Rect(
                cell[0] * self.cell_size,
                cell[1] * self.cell_size,
                self.cell_size,
                self.cell_size
            )
            pygame.draw.rect(self.screen, (0, 255, 0), rect)
        
        # Draw food
        food_rect = pygame.Rect(
            self.food.position[0] * self.cell_size,
            self.food.position[1] * self.cell_size,
            self.cell_size,
            self.cell_size
        )
        pygame.draw.rect(self.screen, (255, 0, 0), food_rect)
        
        # Draw score (top-left)
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))

        # Draw game over screen or name entry
        if self.game_over:
            self._draw_game_over_screen()
        
        pygame.display.flip()

    def _draw_game_over_screen(self):
        """Draw game over and leaderboard screen."""
        if self.entering_name:
            # Draw name entry
            font = pygame.font.Font(None, 48)
            name_text = font.render("HIGH SCORE!", True, (255, 215, 0))
            text_rect = name_text.get_rect(center=(320, 180))
            self.screen.blit(name_text, text_rect)
            
            font = pygame.font.Font(None, 36)
            prompt_text = font.render("Enter your name:", True, (255, 255, 255))
            prompt_rect = prompt_text.get_rect(center=(320, 220))
            self.screen.blit(prompt_text, prompt_rect)
            
            # Draw name box
            name_box = pygame.Rect(220, 250, 200, 40)
            pygame.draw.rect(self.screen, (255, 255, 255), name_box, 2)
            
            # Draw player name
            name_display = font.render(self.player_name + "_", True, (255, 255, 255))
            name_display_rect = name_display.get_rect(center=(320, 270))
            self.screen.blit(name_display, name_display_rect)
            
            font = pygame.font.Font(None, 24)
            enter_text = font.render("Press ENTER to save", True, (200, 200, 200))
            enter_rect = enter_text.get_rect(center=(320, 310))
            self.screen.blit(enter_text, enter_rect)
        else:
            # Draw game over text
            font = pygame.font.Font(None, 72)
            game_over_text = font.render("GAME OVER", True, (255, 255, 255))
            text_rect = game_over_text.get_rect(center=(320, 200))
            self.screen.blit(game_over_text, text_rect)
            
            font = pygame.font.Font(None, 36)
            restart_text = font.render("Press SPACE to restart", True, (255, 255, 255))
            restart_rect = restart_text.get_rect(center=(320, 250))
            self.screen.blit(restart_text, restart_rect)
            
            # Draw leaderboard
            self._draw_leaderboard(290)

    def _draw_leaderboard(self, start_y: int):
        """Draw the top 10 scores."""
        font = pygame.font.Font(None, 28)
        title = font.render("TOP 10 SCORES", True, (255, 215, 0))
        title_rect = title.get_rect(center=(320, start_y))
        self.screen.blit(title, title_rect)
        
        top_scores = self.leaderboard.get_top_scores()
        y_offset = 30
        
        for i, entry in enumerate(top_scores, 1):
            line = f"{i}. {entry['name'][:10]:<10} - {entry['score']}"
            score_text = font.render(line, True, (200, 200, 200))
            text_rect = score_text.get_rect(center=(320, start_y + y_offset))
            self.screen.blit(score_text, text_rect)
            y_offset += 25
        
        if not top_scores:
            empty_text = font.render("No scores yet!", True, (150, 150, 150))
            empty_rect = empty_text.get_rect(center=(320, start_y + 30))
            self.screen.blit(empty_text, empty_rect)

    def _restart_game(self):
        """Restart the game with initial state."""
        self.game_over = False
        self.entering_name = False
        self.score = 0
        self.player_name = ""
        self.snake = Snake()
        self.food = Food()
