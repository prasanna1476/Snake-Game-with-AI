import pygame
import random
import sys
pygame.init()
WIDTH, HEIGHT = 600, 400
CELL = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game with AI")
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
snake = [(100, 100)]
direction = (CELL, 0)
food = (random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL))
clock = pygame.time.Clock()
def draw_snake():
    for x, y in snake:
        pygame.draw.rect(screen, GREEN, (x, y, CELL, CELL))
def draw_food():
    pygame.draw.rect(screen, RED, (food[0], food[1], CELL, CELL))
def ai_move():
    global direction
    head_x, head_y = snake[0]
    food_x, food_y = food
    if abs(food_x - head_x) > abs(food_y - head_y):
        if food_x > head_x:
            direction = (CELL, 0)
        else:
            direction = (-CELL, 0)
    else:
        if food_y > head_y:
            direction = (0, CELL)
        else:
            direction = (0, -CELL)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    ai_move()
    head_x, head_y = snake[0]
    new_head = (head_x + direction[0], head_y + direction[1])
    if (
        new_head in snake
        or new_head[0] < 0 or new_head[0] >= WIDTH
        or new_head[1] < 0 or new_head[1] >= HEIGHT
    ):
        print("Game Over! Final Score:", len(snake) - 1)
        pygame.quit()
        sys.exit()
    snake.insert(0, new_head)
    if new_head == food:
        food = (random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL))
    else:
        snake.pop()
    screen.fill(BLACK)
    draw_snake()
    draw_food()
    pygame.display.flip()
    clock.tick(10)