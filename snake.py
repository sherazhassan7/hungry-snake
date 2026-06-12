import pygame
import random

CELL_SIZE = 20
GRID_WIDTH = 50  #number of cells on the screen horizontally
GRID_HEIGHT = 30  #number of cells on the screen vertically
WINDOW_WIDTH = CELL_SIZE * GRID_WIDTH
WINDOW_HEIGHT = CELL_SIZE * GRID_HEIGHT

snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
food_position = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))

pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")
font = pygame.font.Font(None, 36)
clock = pygame.time.Clock()

game_started = False
game_over = False
dx = 1
dy = 0
running = True

while running:
    clock.tick(10)  #Setting up the game speed (10 frames per second)

    # ==================== EVENT HANDLING ====================
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if not game_started:
                game_started = True

            elif game_over:
                if event.key == pygame.K_r:
                    snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
                    food_position = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
                    dx = 1
                    dy = 0
                    game_over = False

            else:
                if event.key == pygame.K_UP:
                    if dy != 1:  #Preventing the snake from reversing direction
                        dx = 0
                        dy = -1
                elif event.key == pygame.K_DOWN:
                    if dy != -1:
                        dx = 0
                        dy = 1
                elif event.key == pygame.K_LEFT:
                    if dx != 1:
                        dx = -1
                        dy = 0
                elif event.key == pygame.K_RIGHT:
                    if dx != -1:
                        dx = 1
                        dy = 0

   
    if not game_started:        #start screen
        screen.fill((0, 0, 0))
        title_text = font.render("SNAKE GAME", True, (0, 255, 0))
        start_text = font.render("Press any key to start", True, (255, 255, 255))
        screen.blit(title_text, (WINDOW_WIDTH // 2 - title_text.get_width() // 2, WINDOW_HEIGHT // 2 - 40))
        screen.blit(start_text, (WINDOW_WIDTH // 2 - start_text.get_width() // 2, WINDOW_HEIGHT // 2 + 10))
        pygame.display.flip()

    elif game_over:   #game over screen
        screen.fill((0, 0, 0))
        game_over_text = font.render("GAME OVER", True, (255, 0, 0))
        final_score = font.render(f"Final Score: {len(snake) - 1}", True, (255, 255, 255))
        restart_text = font.render("Press R to Restart", True, (255, 255, 255))
        screen.blit(game_over_text, (WINDOW_WIDTH // 2 - game_over_text.get_width() // 2, WINDOW_HEIGHT // 2 - 40))
        screen.blit(final_score, (WINDOW_WIDTH // 2 - final_score.get_width() // 2, WINDOW_HEIGHT // 2 + 10))
        screen.blit(restart_text, (WINDOW_WIDTH // 2 - restart_text.get_width() // 2, WINDOW_HEIGHT // 2 + 60))
        pygame.display.flip()

    else:
       
        head_x, head_y = snake[0]
        new_head = (head_x + dx, head_y + dy)
        snake.insert(0, new_head)

        if (new_head[0] < 0 or new_head[0] > GRID_WIDTH - 1 or new_head[1] < 0 or new_head[1] > GRID_HEIGHT - 1):  # checking for collision with the walls
            game_over = True

        if new_head in snake[1:]:  #checking for collision with itself
            game_over = True

        if new_head == food_position:  #If the snake eats the food
            food_position = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))  # Generate new food position
        else:
            snake.pop()  #Removing the tail of the snake to keep it the same length

        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, (255, 0, 0), (food_position[0] * CELL_SIZE, food_position[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE))  # Drawing the food as a red square
        for segment in snake:
            pygame.draw.rect(screen, (0, 255, 0), (segment[0] * CELL_SIZE, segment[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        score_text = font.render(f"Score: {len(snake) - 1}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        pygame.display.flip()

pygame.quit()